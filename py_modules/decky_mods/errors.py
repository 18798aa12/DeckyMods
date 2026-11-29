"""Errors whose text is safe to display without credentials or private URLs."""

from .i18n import Message


class ModsError(Exception):
    """An actionable, sanitized user-facing failure."""

    def __str__(self) -> str:
        # Preserve marked messages when callers cache str(error) before the
        # frontend has reported the console locale. Ordinary errors are unchanged.
        if len(self.args) == 1 and isinstance(self.args[0], Message):
            return self.args[0]
        return super().__str__()
