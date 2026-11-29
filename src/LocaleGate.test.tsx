import { act, cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { useEffect } from "react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { mocks } from "./test/AppHarness";
import { LocaleGate } from "./LocaleGate";
import { setUiLanguage, t } from "./i18n";

beforeEach(() => setUiLanguage("en"));
afterEach(() => { cleanup(); vi.unstubAllGlobals(); setUiLanguage("en"); });

function LoadedPanel({ onLoad }: { onLoad: () => void }) {
  useEffect(onLoad, [onLoad]);
  return <div>{t("Nexus 账号")}</div>;
}

describe("language startup boundary", () => {
  it("sets the backend language before mounting any panel that loads data", async () => {
    vi.stubGlobal("SteamClient", { Settings: { GetCurrentLanguage: async () => "sc_schinese" } });
    let finish!: (value: "zh") => void;
    mocks.setLanguage.mockReturnValue(new Promise<"zh">((resolve) => { finish = resolve; }));
    const onLoad = vi.fn();
    render(<LocaleGate><LoadedPanel onLoad={onLoad} /></LocaleGate>);
    expect(document.body.textContent).toBe("DeckyMods…");
    await waitFor(() => expect(mocks.setLanguage).toHaveBeenCalledWith("zh"));
    expect(onLoad).not.toHaveBeenCalled();
    expect(screen.queryByText("Nexus 账号")).toBeNull();
    await act(async () => finish("zh"));
    expect(await screen.findByText("Nexus 账号")).toBeTruthy();
    expect(onLoad).toHaveBeenCalledTimes(1);
  });

  it("initializes English when Steam cannot supply a language", async () => {
    vi.stubGlobal("SteamClient", undefined);
    vi.stubGlobal("LocalizationManager", undefined);
    const onLoad = vi.fn();
    render(<LocaleGate><LoadedPanel onLoad={onLoad} /></LocaleGate>);
    expect(await screen.findByText("Nexus account")).toBeTruthy();
    expect(mocks.setLanguage).toHaveBeenCalledWith("en");
    expect(onLoad).toHaveBeenCalledTimes(1);
  });

  it("keeps data panels blocked on a failed handshake and permits a retry", async () => {
    vi.stubGlobal("SteamClient", { Settings: { GetCurrentLanguage: async () => "english" } });
    mocks.setLanguage.mockRejectedValueOnce(new Error("private backend error"));
    const onLoad = vi.fn();
    render(<LocaleGate><LoadedPanel onLoad={onLoad} /></LocaleGate>);
    expect(await screen.findByRole("alert")).toHaveProperty("textContent", "Could not initialize the plugin language. Please try again.");
    expect(document.body.textContent).not.toContain("private backend error");
    expect(onLoad).not.toHaveBeenCalled();
    fireEvent.click(screen.getByRole("button", { name: "Retry" }));
    expect(await screen.findByText("Nexus account")).toBeTruthy();
    expect(onLoad).toHaveBeenCalledTimes(1);
  });
});
