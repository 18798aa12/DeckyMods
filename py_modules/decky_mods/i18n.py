"""Console-selected presentation language, shared by RPC and background workers.

Only explicitly marked plugin messages and known persisted diagnostic fields are
localized. Game names, mod descriptions, URLs, paths, and other user/source data
are never passed through a general text replacement operation.
"""

from __future__ import annotations

from .messages import DATA_MESSAGES, MESSAGES

_language = "en"
_CHINESE = {"zh", "chinese", "schinese", "tchinese", "simplifiedchinese", "traditionalchinese"}
_DIAGNOSTIC_FIELDS = {
    "error",
    "recovery_error",
    "blocked_reason",
    "reason",
    "message",
    "source_label",
}
_DIAGNOSTIC_LISTS = {"warnings", "requirements"}
_ENGLISH_MESSAGES = {
    english: chinese for chinese, english in MESSAGES.items() if "{v" not in chinese
}


def normalize_language(value: object) -> str:
    """Steam Chinese aliases use Chinese; every other or unknown locale uses English."""
    if not isinstance(value, str):
        return "en"
    code = value.strip().lower().replace("_", "-")
    if code.startswith("sc-"):
        code = code[3:]
    return "zh" if code in _CHINESE or code.startswith("zh-") else "en"


def set_language(value: object) -> str:
    """One Steam console owns this backend; worker threads use the same selection."""
    global _language
    _language = normalize_language(value)
    return _language


class Message(str):
    """A string that retains its source and parameters until presentation.

    Keeping this provenance allows cached startup failures, module-level labels,
    and background-job messages to follow the language selected after imports.
    It remains a normal string for existing persistence and deployment code.
    """

    def __new__(
        cls, source: str, parameters: dict | None = None, english: str | None = None
    ) -> Message:
        translated = MESSAGES.get(source, source) if english is None else english
        template = source if _language == "zh" else translated
        value = template.format(**parameters) if parameters else template
        instance = super().__new__(cls, value)
        instance.source = source
        instance.parameters = parameters
        instance.english = translated
        return instance

    def render(self) -> str:
        template = self.source if _language == "zh" else self.english
        return template.format(**self.parameters) if self.parameters else template

    def __str__(self) -> str:
        return self.render()

    def __format__(self, format_spec: str) -> str:
        return format(self.render(), format_spec)

    def __reduce_ex__(self, protocol):
        return Message, (self.source, self.parameters, self.english)


def tr(source: str, **parameters) -> Message:
    """Mark a reviewed message; interpolation values remain verbatim."""
    return Message(source, parameters or None)


def data_text(value: str) -> str:
    """Mark only translated prose in the validated bundled catalog/guide data."""
    if value in DATA_MESSAGES:
        return Message(value, english=DATA_MESSAGES[value])
    return value


def _diagnostic(value: str) -> str:
    # Existing versions persisted plain messages. Exact known-message matches
    # recover their language without touching arbitrary descriptions or names.
    source = value if value in MESSAGES else _ENGLISH_MESSAGES.get(value)
    if source is not None and "{v" not in source:
        return tr(source).render()
    return value


def localize(value, *, diagnostic: bool = False):
    """Return an RPC-safe copy, rendering marked strings in the selected locale."""
    if isinstance(value, Message):
        return value.render()
    if isinstance(value, str):
        return _diagnostic(value) if diagnostic else value
    if isinstance(value, dict):
        return {
            key: localize(item, diagnostic=key in _DIAGNOSTIC_FIELDS | _DIAGNOSTIC_LISTS)
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [localize(item, diagnostic=diagnostic) for item in value]
    if isinstance(value, tuple):
        return tuple(localize(item, diagnostic=diagnostic) for item in value)
    return value
