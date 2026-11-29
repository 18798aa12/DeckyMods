"""Console language changes presentation without changing game or deployment data."""

import copy
import json
import re
from pathlib import Path

import pytest
from decky_mods.catalog import load_catalog
from decky_mods.errors import ModsError
from decky_mods.i18n import localize, normalize_language, set_language, tr
from decky_mods.install_guides import InstallGuides

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(autouse=True)
def reset_language():
    set_language("en")
    yield
    set_language("en")


@pytest.mark.parametrize(
    "value", ["zh", "zh_CN", "zh-TW", "zh-Hant-HK", "schinese", "tchinese", "sc_schinese"]
)
def test_chinese_console_locales_use_original_chinese(value):
    assert normalize_language(value) == "zh"
    set_language(value)
    assert str(tr("更新版本格式无效")) == "更新版本格式无效"


@pytest.mark.parametrize("value", ["english", "en-US", "french", "japanese", "zhang", "", None, {}])
def test_every_other_or_unknown_console_locale_uses_english(value):
    assert normalize_language(value) == "en"
    set_language(value)
    assert str(tr("更新版本格式无效")) == "Invalid update-version format."


def test_messages_created_before_console_detection_follow_selected_language():
    message = tr("更新版本格式无效")
    cached = {"error": str(ModsError(message)), "warnings": [message]}
    copied = copy.deepcopy(cached)
    set_language("zh")
    assert localize(copied) == {"error": "更新版本格式无效", "warnings": ["更新版本格式无效"]}
    set_language("en")
    assert localize(copied)["error"] == "Invalid update-version format."


def test_dynamic_values_and_nonmessage_fields_are_never_translated():
    name = "更新版本格式无效"
    value = {
        "name": name,
        "description": name,
        "path": "/home/deck/文档/皮肤{user-text}",
        "source_url": "https://example.invalid/中文",
        "error": "来自外部来源的原始说明",
        "message": tr("Steam 游戏 {v0}", v0=name),
    }
    result = localize(value)
    assert result == {**value, "message": "Steam game " + name}
    set_language("zh")
    assert localize(value) == {**value, "message": "Steam 游戏 " + name}


def test_persisted_plugin_errors_follow_locale_without_translating_user_titles():
    value = {"error": "Invalid update-version format.", "name": "Invalid update-version format."}
    set_language("zh")
    assert localize(value) == {"error": "更新版本格式无效", "name": value["name"]}
    set_language("en")
    assert localize({"error": "更新版本格式无效"}) == {"error": "Invalid update-version format."}


def test_chinese_catalog_is_the_original_data_and_english_changes_only_prose():
    original = json.loads((ROOT / "data/games.json").read_text())
    catalog = load_catalog(ROOT)
    english = localize(catalog)
    set_language("zh")
    assert localize(catalog) == original
    assert len(english) == len(original) == 145
    for source, translated in zip(original, english, strict=True):
        assert set(source) == set(translated)
        for key in source:
            if key != "requirements":
                assert translated[key] == source[key]
        assert not re.search(r"[\u3400-\u9fff]", " ".join(translated["requirements"]))


def test_cached_installation_guides_switch_language_and_preserve_technical_fields():
    original = json.loads((ROOT / "data/install_guides.json").read_text())["games"]
    guides = InstallGuides(ROOT)
    cached = guides._load()
    english = localize(cached)
    set_language("zh")
    chinese = localize(cached)
    assert len(chinese) == len(english) == len(original) == 113
    for source, zh, en in zip(original, chinese, english, strict=True):
        for key in ("game_id", "name", "steam_app_ids", "sources"):
            assert zh[key] == en[key] == source[key]
        assert zh["notes"] == source.get("notes", [])
        assert not re.search(r"[\u3400-\u9fff]", " ".join(en["notes"]))
        for before, localized_zh, localized_en in zip(
            source["methods"], zh["methods"], en["methods"], strict=True
        ):
            for key in ("label", "versions", "format", "destination", "requirements"):
                assert localized_zh[key] == before[key]
                text = json.dumps(localized_en[key], ensure_ascii=False)
                assert not re.search(r"[\u3400-\u9fff]", text)
            for key in ("id", "source_urls"):
                assert localized_zh[key] == localized_en[key] == before[key]
            assert localized_zh["can_install"] is localized_en["can_install"] is False
            assert localized_zh["install_mode"] is localized_en["install_mode"] is None


def test_module_level_installation_labels_follow_late_console_detection():
    guides = InstallGuides(ROOT)
    game = {"id": "stardewvalley", "steam_app_ids": ["413150"]}
    set_language("zh")
    chinese = localize(guides.for_game(game))
    profile = next(method for method in chinese["methods"] if method["id"] == "profile-smapi")
    assert profile["label"] == "SMAPI 单个 MOD / Content Pack"
    assert profile["destination"] == "Mods/<manifest 所在目录>"
    assert profile["install_mode"] == "method:profile-smapi"
    set_language("en")
    english = localize(guides.for_game(game))
    profile = next(method for method in english["methods"] if method["id"] == "profile-smapi")
    assert profile["label"] == "SMAPI single mod / Content Pack"
    assert profile["destination"] == "Mods/<manifest directory>"
    assert profile["install_mode"] == "method:profile-smapi"
