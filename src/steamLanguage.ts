import { normalizeUiLanguage, type UiLanguage } from "./i18n";

export interface SteamLanguageEnvironment {
  readonly SteamClient?: {
    readonly Settings?: {
      GetCurrentLanguage?: () => unknown | Promise<unknown>;
    };
  };
  readonly LocalizationManager?: {
    readonly m_rgLocalesToUse?: readonly unknown[];
  };
}

/** Use Steam's selected UI language; browser and operating-system locales are not authoritative. */
export async function detectSteamLanguage(
  environment: SteamLanguageEnvironment = globalThis as unknown as SteamLanguageEnvironment,
  timeoutMs = 1500,
): Promise<UiLanguage> {
  let timer: ReturnType<typeof setTimeout> | undefined;
  try {
    const settings = environment.SteamClient?.Settings;
    if (typeof settings?.GetCurrentLanguage === "function") {
      const value = await Promise.race([
        Promise.resolve().then(() => settings.GetCurrentLanguage!()),
        new Promise<null>((resolve) => { timer = setTimeout(() => resolve(null), timeoutMs); }),
      ]);
      if (typeof value === "string" && value.trim()) return normalizeUiLanguage(value);
    }
  } catch {
    // Steam can briefly expose an unavailable Settings interface during startup.
  } finally {
    if (timer !== undefined) clearTimeout(timer);
  }
  try {
    return normalizeUiLanguage(environment.LocalizationManager?.m_rgLocalesToUse?.[0]);
  } catch {
    return "en";
  }
}
