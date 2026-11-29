import { englishMessages } from "./messages";

export type UiLanguage = "en" | "zh";
export type MessageKey = keyof typeof englishMessages;

let uiLanguage: UiLanguage = "en";

/** Steam may return its language name, a sc_ alias, or a standard locale tag. */
export function normalizeUiLanguage(value: unknown): UiLanguage {
  if (typeof value !== "string") return "en";
  const language = value.trim().toLowerCase().replaceAll("_", "-").replace(/^sc-/, "");
  return /^(?:schinese|tchinese|chinese|simplifiedchinese|traditionalchinese)$/.test(language)
    || /^zh(?:-|$)/.test(language) ? "zh" : "en";
}

export function setUiLanguage(language: UiLanguage): void {
  uiLanguage = language;
}

export function getUiLanguage(): UiLanguage {
  return uiLanguage;
}

/** Translate only catalog-owned text. Inserted titles, paths and other data stay verbatim. */
export function t(key: MessageKey, ...values: readonly (string | number)[]): string {
  const template = uiLanguage === "zh" ? key : englishMessages[key];
  return template.replace(/\{(\d+)\}/g, (token, index: string) => {
    const value = values[Number(index)];
    return value === undefined ? token : String(value);
  });
}
