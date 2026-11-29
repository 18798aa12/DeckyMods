import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { getUiLanguage, normalizeUiLanguage, setUiLanguage, t } from "./i18n";
import { detectSteamLanguage } from "./steamLanguage";

beforeEach(() => setUiLanguage("en"));
afterEach(() => { setUiLanguage("en"); vi.useRealTimers(); });

describe("console language", () => {
  it.each(["schinese", "tchinese", "sc_schinese", "sc_tchinese", "zh", "zh_CN", "zh-TW", "zh-Hans", "zh-Hant", " ZH_hk "])("recognizes Chinese Steam locale %s", (value) => {
    expect(normalizeUiLanguage(value)).toBe("zh");
  });

  it.each(["english", "sc_english", "de", "japanese", "en-US", "unknown", "", null, undefined, 3])("uses English for non-Chinese or unknown locale %s", (value) => {
    expect(normalizeUiLanguage(value)).toBe("en");
  });

  it("prefers the selected Steam language over another fallback locale", async () => {
    expect(await detectSteamLanguage({
      SteamClient: { Settings: { GetCurrentLanguage: async () => "english" } },
      LocalizationManager: { m_rgLocalesToUse: ["schinese"] },
    })).toBe("en");
  });

  it("uses Steam's localization manager when the Settings API is unavailable", async () => {
    expect(await detectSteamLanguage({ LocalizationManager: { m_rgLocalesToUse: ["sc_tchinese", "english"] } })).toBe("zh");
    expect(await detectSteamLanguage({})).toBe("en");
  });

  it("handles an API rejection and uses only the first Steam fallback locale", async () => {
    expect(await detectSteamLanguage({
      SteamClient: { Settings: { GetCurrentLanguage: async () => { throw new Error("unavailable"); } } },
      LocalizationManager: { m_rgLocalesToUse: ["english", "schinese"] },
    })).toBe("en");
  });

  it("bounds an unresponsive Settings API without adopting browser language", async () => {
    vi.useFakeTimers();
    const result = detectSteamLanguage({
      SteamClient: { Settings: { GetCurrentLanguage: () => new Promise<string>(() => {}) } },
      LocalizationManager: { m_rgLocalesToUse: ["zh-CN"] },
    }, 50);
    await vi.advanceTimersByTimeAsync(50);
    expect(await result).toBe("zh");
    expect(vi.getTimerCount()).toBe(0);
  });
});

describe("presentation catalog", () => {
  it("keeps original Chinese and changes the same key to English at call time", () => {
    expect(t("Nexus 账号")).toBe("Nexus account");
    setUiLanguage("zh");
    expect(getUiLanguage()).toBe("zh");
    expect(t("Nexus 账号")).toBe("Nexus 账号");
    expect(t("展开游戏列表（{0}）", 5)).toBe("展开游戏列表（5）");
    setUiLanguage("en");
    expect(t("展开游戏列表（{0}）", 5)).toBe("Expand game list (5)");
  });

  it("preserves dynamic titles and does not translate or reformat inserted values", () => {
    const title = "玩家的 MOD {1} <script>";
    expect(t("{0} 下载进度", title)).toBe(`${title} download progress`);
    setUiLanguage("zh");
    expect(t("{0} 下载进度", title)).toBe(`${title} 下载进度`);
  });
});
