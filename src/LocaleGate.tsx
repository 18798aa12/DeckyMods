import { useEffect, useState, type ReactNode } from "react";
import { Action, Note } from "./controls";
import { setUiLanguage, t } from "./i18n";
import { backend } from "./rpc";
import { detectSteamLanguage } from "./steamLanguage";
import { styles } from "./styles";

/** No data panel mounts until Python and the frontend agree on the console language. */
export function LocaleGate({ children }: { readonly children: ReactNode }) {
  const [state, setState] = useState<"pending" | "ready" | "failed">("pending");
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    let active = true;
    setState("pending");
    void (async () => {
      const language = await detectSteamLanguage();
      if (!active) return;
      setUiLanguage(language);
      const confirmed = await backend.setLanguage(language);
      if (confirmed !== language) throw new Error("Language initialization did not match");
      if (active) setState("ready");
    })().catch(() => { if (active) setState("failed"); });
    return () => { active = false; };
  }, [attempt]);

  if (state === "ready") return children;
  if (state === "failed") return (
    <>
      <div role="alert" style={styles.error}>{t("无法初始化插件语言，请重试。")}</div>
      <Action onClick={() => setAttempt((value) => value + 1)}>{t("重试")}</Action>
    </>
  );
  // Keep the pre-detection placeholder language-neutral to avoid an English
  // flash on a Chinese console before Steam answers the language request.
  return <Note>DeckyMods…</Note>;
}
