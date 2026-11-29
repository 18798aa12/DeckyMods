import { act, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import { StrictMode } from "react";
import type { GameView, Status } from "./types";
import { mocks, auth, game, gameView, job, plan, status, selectGame } from "./test/AppHarness";
import { App } from "./App";

describe("DeckyMods workflows", () => {
  it("keeps game and installed mod lists folded until requested", async () => {
    render(<App />);
    await screen.findByText("DeckyMods 0.1.0");
    expect(
      screen.queryByRole("button", { name: "Select Resident Evil 4" }),
    ).toBeNull();
    await selectGame();
    expect(screen.queryByText("示例服装")).toBeNull();
    fireEvent.click(
      screen.getByRole("button", { name: "Expand installed mods (1)" }),
    );
    expect(await screen.findByRole("button", { name: "Expand “示例服装”" })).toBeTruthy();
    expect(screen.queryByRole("button", { name: "Disable mod" })).toBeNull();
  });
  it("keeps a requested MOD list open after delayed game selection and polling", async () => {
    vi.useFakeTimers();
    let finishSelection: ((value: GameView) => void) | undefined;
    mocks.getGame.mockImplementationOnce(() => new Promise<GameView>((resolve) => {
      finishSelection = resolve;
    }));
    render(<App />);
    await act(async () => {});
    fireEvent.click(screen.getByRole("button", { name: "Expand game list (1)" }));
    fireEvent.click(screen.getByRole("button", { name: "Select Resident Evil 4" }));
    expect(screen.queryByText("Current game: Resident Evil 4")).toBeNull();
    expect(screen.queryByRole("button", { name: "Expand installed mods (1)" })).toBeNull();
    await act(async () => { finishSelection?.(gameView); });
    expect(screen.getByText("Current game: Resident Evil 4")).toBeTruthy();
    await act(async () => {
      fireEvent.click(screen.getByRole("button", { name: "Expand installed mods (1)" }));
    });
    expect(screen.getByRole("button", { name: "Expand “示例服装”" })).toBeTruthy();
    await act(async () => { vi.advanceTimersByTime(3000); });
    expect(mocks.getGame).toHaveBeenCalledTimes(2);
    expect(screen.getByRole("button", { name: "Expand “示例服装”" })).toBeTruthy();
    expect(screen.queryByRole("button", { name: "Disable mod" })).toBeNull();
  });
  it("binds a masked API key and clears it after success", async () => {
    mocks.bindAccount.mockResolvedValue({
      ...auth,
      connected: true,
      name: "player",
    });
    render(<App />);
    fireEvent.click(
      await screen.findByRole("button", { name: "Expand Nexus account" }),
    );
    const key = screen.getByLabelText("Nexus API Key") as HTMLInputElement;
    expect(key.type).toBe("password");
    fireEvent.change(key, { target: { value: "private-key" } });
    fireEvent.click(screen.getByText("Bind account"));
    await waitFor(() =>
      expect(mocks.bindAccount).toHaveBeenCalledWith("private-key"),
    );
    await waitFor(() => expect(key.value).toBe(""));
    expect(await screen.findByText("player · Free member")).toBeTruthy();
  });
  it("asks free members to confirm the selected file on the Nexus website", async () => {
    mocks.resolveMod.mockResolvedValue({
      game_id: "re4",
      mod_id: 42,
      name: "示例 MOD",
      author: "author",
      summary: "summary",
      page_url: "https://www.nexusmods.com/residentevil42023/mods/42",
      files: [
        {
          file_id: 9,
          name: "主文件",
          version: "1",
          category: "MAIN",
          size_bytes: 100,
          description: "",
          primary: true,
        },
        {
          file_id: 10,
          name: "可选文件",
          version: "1",
          category: "OPTIONAL",
          size_bytes: 10,
          description: "",
          primary: false,
        },
      ],
    });
    const browser =
      "https://www.nexusmods.com/residentevil42023/mods/42?tab=files&file_id=10";
    mocks.beginDownload.mockResolvedValue({
      ...job,
      phase: "awaiting_browser",
      browser_url: browser,
    });
    render(<App />);
    await selectGame();
    fireEvent.change(screen.getByLabelText("Mod ID or Nexus URL"), {
      target: { value: "42" },
    });
    fireEvent.click(screen.getByText("Find mod"));
    await screen.findByText("Author: author");
    const download = screen.getByText("Get selected file") as HTMLButtonElement;
    expect(download.disabled).toBe(true);
    fireEvent.change(screen.getByLabelText("Choose a download file"), {
      target: { value: "10" },
    });
    fireEvent.click(download);
    await waitFor(() =>
      expect(mocks.beginDownload).toHaveBeenCalledWith("re4", 42, 10),
    );
    expect(mocks.external).toHaveBeenCalledWith(browser);
    expect(
      await screen.findByText(/Free members must confirm the download on the Nexus website/),
    ).toBeTruthy();
  });
  it("keeps an archive picker result across the QAM hidden interval", async () => {
    let resolveFile: ((value: { path: string }) => void) | undefined;
    mocks.picker.mockImplementation(
      () =>
        new Promise<{ path: string }>((resolve) => {
          resolveFile = resolve;
        }),
    );
    mocks.importArchive.mockResolvedValue(job);
    const view = render(<App />);
    await selectGame();
    fireEvent.click(screen.getByText("Select a local mod archive"));
    await waitFor(() => expect(mocks.picker).toHaveBeenCalled());
    mocks.visible.mockReturnValue(false);
    view.rerender(<App />);
    await act(async () => {
      resolveFile?.({ path: "/home/deck/Downloads/服装.zip" });
    });
    await waitFor(() =>
      expect(mocks.importArchive).toHaveBeenCalledWith(
        "re4",
        "/home/deck/Downloads/服装.zip",
        "服装",
      ),
    );
    mocks.visible.mockReturnValue(true);
    view.rerender(<App />);
    expect(await screen.findByText("Archive queued for inspection")).toBeTruthy();
  });
  it("uses the backend download directory for custom users and XDG locations", async () => {
    mocks.getImportDirectory.mockResolvedValue("/home/player/下载");
    mocks.picker.mockResolvedValue({ path: "/home/player/下载/服装.zip" });
    mocks.importArchive.mockResolvedValue(job);
    render(<App />);
    await selectGame();
    fireEvent.click(screen.getByText("Select a local mod archive"));
    await waitFor(() =>
      expect(mocks.importArchive).toHaveBeenCalledWith(
        "re4",
        "/home/player/下载/服装.zip",
        "服装",
      ),
    );
    expect(mocks.getImportDirectory).toHaveBeenCalledOnce();
    expect(mocks.picker.mock.calls[0]?.[1]).toBe("/home/player/下载");
  });
  it("keeps the picker closed when its directory cannot be read and permits retry", async () => {
    mocks.getImportDirectory
      .mockRejectedValueOnce(new Error("下载目录暂时不可用，请重试"))
      .mockResolvedValueOnce("/home/player/Downloads");
    mocks.picker.mockResolvedValue({ path: "/home/player/Downloads/mod.7z" });
    mocks.importArchive.mockResolvedValue(job);
    render(<App />);
    await selectGame();
    fireEvent.click(screen.getByText("Select a local mod archive"));
    await screen.findByText(/Could not read the import folder. Please try again/);
    expect(mocks.picker).not.toHaveBeenCalled();
    expect(mocks.importArchive).not.toHaveBeenCalled();
    fireEvent.click(screen.getByText("Select a local mod archive"));
    await waitFor(() => expect(mocks.importArchive).toHaveBeenCalledOnce());
    expect(mocks.picker.mock.calls[0]?.[1]).toBe("/home/player/Downloads");
  });
  it("does not open a stale picker when the plugin unmounts during directory lookup", async () => {
    let releaseDirectory: ((value: string) => void) | undefined;
    mocks.getImportDirectory.mockImplementation(
      () =>
        new Promise<string>((resolve) => {
          releaseDirectory = resolve;
        }),
    );
    const view = render(<App />);
    await selectGame();
    fireEvent.click(screen.getByText("Select a local mod archive"));
    await waitFor(() => expect(releaseDirectory).toBeTypeOf("function"));
    expect(
      (screen.getByText("Current: Resident Evil 4") as HTMLButtonElement).disabled,
    ).toBe(true);
    view.unmount();
    await act(async () => {
      releaseDirectory?.("/home/player/Downloads");
    });
    expect(mocks.picker).not.toHaveBeenCalled();
    expect(mocks.importArchive).not.toHaveBeenCalled();
  });
  it("rejects a malformed directory response without guessing another location", async () => {
    mocks.getImportDirectory.mockResolvedValue("relative/downloads");
    render(<App />);
    await selectGame();
    fireEvent.click(screen.getByText("Select a local mod archive"));
    await screen.findByText("Invalid import folder. Please try again.");
    expect(mocks.picker).not.toHaveBeenCalled();
    expect(mocks.importArchive).not.toHaveBeenCalled();
  });
  it("rejects picker folders without sending an import", async () => {
    mocks.picker.mockResolvedValue({ path: "/home/deck/Downloads/folder" });
    render(<App />);
    await selectGame();
    fireEvent.click(screen.getByText("Select a local mod archive"));
    expect(await screen.findByRole("alert")).toHaveProperty(
      "textContent",
      expect.stringContaining("ZIP, 7z, or RAR"),
    );
    expect(mocks.importArchive).not.toHaveBeenCalled();
  });
  it("requires conflict acknowledgement before installing a ready plan", async () => {
    mocks.getStatus.mockResolvedValue({ ...status, jobs: [job] });
    mocks.getPlan.mockResolvedValue(plan);
    mocks.installPlan.mockResolvedValue({ ...job, phase: "complete" });
    render(<App />);
    fireEvent.click(
      await screen.findByRole("button", { name: "Expand download and installation tasks (1)" }),
    );
    fireEvent.click(screen.getByText("Preview installation"));
    await screen.findByText("example.pak");
    const install = screen.getByText("Confirm installation") as HTMLButtonElement;
    expect(install.disabled).toBe(true);
    fireEvent.click(screen.getByLabelText("I confirm overwriting the conflicting files above"));
    fireEvent.click(install);
    await waitFor(() =>
      expect(mocks.installPlan).toHaveBeenCalledWith("p1", true),
    );
  });
  it("can disable and uninstall only after explicit confirmation", async () => {
    mocks.setModEnabled.mockResolvedValue({
      ...gameView,
      mods: [{ ...gameView.mods[0], enabled: false }],
    });
    mocks.uninstallMod.mockResolvedValue({ ...gameView, mods: [] });
    render(<App />);
    await selectGame();
    fireEvent.click(screen.getByText("Expand installed mods (1)"));
    fireEvent.click(screen.getByText("Expand “示例服装”"));
    fireEvent.click(screen.getByText("Disable mod"));
    await waitFor(() =>
      expect(mocks.setModEnabled).toHaveBeenCalledWith("re4", "m1", false),
    );
    await screen.findByText("Enable mod");
    fireEvent.click(screen.getByText("Uninstall mod"));
    expect(mocks.uninstallMod).not.toHaveBeenCalled();
    fireEvent.click(screen.getByText("Confirm uninstall of “示例服装”"));
    await waitFor(() =>
      expect(mocks.uninstallMod).toHaveBeenCalledWith("re4", "m1"),
    );
  });
  it("blocks deployment while Steam updates a game and keeps read-only lookup available", async () => {
    const updatingGame = { ...game, updating: true };
    mocks.listGames.mockResolvedValue([updatingGame]);
    mocks.getGame.mockResolvedValue({ ...gameView, game: updatingGame });
    mocks.getStatus.mockResolvedValue({ ...status, jobs: [job] });
    mocks.getPlan.mockResolvedValue({ ...plan, conflicts: [] });
    render(<App />);
    await selectGame();
    expect(screen.getByText(/Installed · Steam update in progress/)).toBeTruthy();
    expect(
      (screen.getByText("Select a local mod archive") as HTMLButtonElement).disabled,
    ).toBe(true);
    fireEvent.change(screen.getByLabelText("Mod ID or Nexus URL"), {
      target: { value: "42" },
    });
    expect((screen.getByText("Find mod") as HTMLButtonElement).disabled).toBe(
      false,
    );
    fireEvent.click(screen.getByText("Expand installed mods (1)"));
    fireEvent.click(screen.getByText("Expand “示例服装”"));
    expect((screen.getByText("Disable mod") as HTMLButtonElement).disabled).toBe(true);
    expect((screen.getByText("Uninstall mod") as HTMLButtonElement).disabled).toBe(true);
    fireEvent.click(screen.getByText("Expand download and installation tasks (1)"));
    fireEvent.click(screen.getByText("Preview installation"));
    await screen.findByText(/Install preview: 示例服装/);
    expect((screen.getByText("Confirm installation") as HTMLButtonElement).disabled).toBe(true);
    expect(mocks.installPlan).not.toHaveBeenCalled();
  });
  it("refreshes a ready task's game after switching to another game", async () => {
    const otherGame = {
      ...game,
      id: "stellar",
      name: "Stellar Blade",
      series: "stellar-blade",
      series_name: "剑星",
    };
    mocks.listGames.mockResolvedValue([
      { ...game, updating: true },
      otherGame,
    ]);
    mocks.getGame.mockResolvedValue({ ...gameView, game: otherGame });
    mocks.getStatus.mockResolvedValue({ ...status, jobs: [job] });
    mocks.getPlan.mockResolvedValue({ ...plan, conflicts: [] });
    const view = render(<App />);
    fireEvent.click(await screen.findByText("Expand game list (2)"));
    fireEvent.click(screen.getByText("Select Stellar Blade"));
    await screen.findByText("Current game: Stellar Blade");
    fireEvent.click(screen.getByText("Expand download and installation tasks (1)"));
    fireEvent.click(screen.getByText("Preview installation"));
    const install = (await screen.findByText("Confirm installation")) as HTMLButtonElement;
    expect(install.disabled).toBe(true);

    mocks.listGames.mockResolvedValue([game, otherGame]);
    mocks.visible.mockReturnValue(false);
    view.rerender(<App />);
    mocks.visible.mockReturnValue(true);
    view.rerender(<App />);
    await waitFor(() => expect(install.disabled).toBe(false));
    expect(screen.getByText("Current game: Stellar Blade")).toBeTruthy();
    expect(mocks.getGame).not.toHaveBeenCalledWith("re4");
  });
  it("preserves a failed action message when background state succeeds", async () => {
    mocks.bindAccount.mockRejectedValue(new Error("账号无效"));
    const view = render(<App />);
    fireEvent.click(await screen.findByText("Expand Nexus account"));
    fireEvent.change(screen.getByLabelText("Nexus API Key"), {
      target: { value: "bad" },
    });
    fireEvent.click(screen.getByText("Bind account"));
    await screen.findByText("账号无效");
    mocks.visible.mockReturnValue(false);
    view.rerender(<App />);
    mocks.visible.mockReturnValue(true);
    view.rerender(<App />);
    await waitFor(() =>
      expect(mocks.getStatus.mock.calls.length).toBeGreaterThan(1),
    );
    expect(screen.getByText("账号无效")).toBeTruthy();
  });
  it("ignores a stale poll that completes after a successful account action", async () => {
    let releasePoll: ((value: Status) => void) | undefined;
    mocks.bindAccount.mockResolvedValue({
      ...auth,
      connected: true,
      name: "fresh-account",
    });
    const view = render(<App />);
    await screen.findByText("DeckyMods 0.1.0");
    await waitFor(() =>
      expect(mocks.getStatus.mock.calls.length).toBeGreaterThan(1),
    );
    mocks.getStatus.mockImplementationOnce(
      () =>
        new Promise<Status>((resolve) => {
          releasePoll = resolve;
        }),
    );
    mocks.visible.mockReturnValue(false);
    view.rerender(<App />);
    mocks.visible.mockReturnValue(true);
    view.rerender(<App />);
    await waitFor(() => expect(releasePoll).toBeTypeOf("function"));
    fireEvent.click(screen.getByText("Expand Nexus account"));
    fireEvent.change(screen.getByLabelText("Nexus API Key"), {
      target: { value: "private" },
    });
    fireEvent.click(screen.getByText("Bind account"));
    await screen.findByText("fresh-account · Free member");
    await act(async () => {
      releasePoll?.(status);
    });
    expect(screen.getByText("fresh-account · Free member")).toBeTruthy();
  });
  it("does not duplicate an import when activated twice before the picker resolves", async () => {
    let releasePicker: ((value: { path: string }) => void) | undefined;
    mocks.picker.mockImplementation(
      () =>
        new Promise<{ path: string }>((resolve) => {
          releasePicker = resolve;
        }),
    );
    mocks.importArchive.mockResolvedValue(job);
    render(
      <StrictMode>
        <App />
      </StrictMode>,
    );
    await selectGame();
    const button = screen.getByText("Select a local mod archive");
    fireEvent.click(button);
    fireEvent.click(button);
    await waitFor(() => expect(mocks.picker).toHaveBeenCalledOnce());
    await act(async () => {
      releasePicker?.({ path: "/home/deck/Downloads/test.7z" });
    });
    await waitFor(() => expect(mocks.importArchive).toHaveBeenCalledOnce());
  });
  it("treats native picker cancellation as cancellation and permits retry", async () => {
    mocks.picker
      .mockRejectedValueOnce("User canceled")
      .mockResolvedValueOnce({ path: "/home/deck/Downloads/test.rar" });
    mocks.importArchive.mockResolvedValue(job);
    render(<App />);
    await selectGame();
    fireEvent.click(screen.getByText("Select a local mod archive"));
    await screen.findByText("Select a local mod archive");
    expect(screen.queryByRole("alert")).toBeNull();
    expect(mocks.importArchive).not.toHaveBeenCalled();
    fireEvent.click(screen.getByText("Select a local mod archive"));
    await waitFor(() =>
      expect(mocks.importArchive).toHaveBeenCalledWith(
        "re4",
        "/home/deck/Downloads/test.rar",
        "test",
      ),
    );
  });
  it("clears a consumed signed NXM URI even when the download is rejected", async () => {
    mocks.acceptNxm.mockRejectedValue(new Error("NXM 已过期"));
    render(<App />);
    await selectGame();
    const input = screen.getByLabelText(
      "Paste an NXM link (optional)",
    ) as HTMLInputElement;
    fireEvent.change(input, {
      target: { value: "nxm://game/mods/42/files/9?key=private" },
    });
    fireEvent.click(screen.getByText("Receive NXM download"));
    await screen.findByText("NXM 已过期");
    expect(input.value).toBe("");
    expect(mocks.acceptNxm).toHaveBeenCalledWith(
      "nxm://game/mods/42/files/9?key=private",
    );
  });
  it("blocks a plan that the adapter marked unsupported", async () => {
    mocks.getStatus.mockResolvedValue({ ...status, jobs: [job] });
    mocks.getPlan.mockResolvedValue({
      ...plan,
      conflicts: [],
      can_install: false,
      blocked_reason: "该安装布局尚未适配",
    });
    render(<App />);
    fireEvent.click(await screen.findByText("Expand download and installation tasks (1)"));
    fireEvent.click(screen.getByText("Preview installation"));
    await screen.findByText("该安装布局尚未适配");
    expect((screen.getByText("Confirm installation") as HTMLButtonElement).disabled).toBe(
      true,
    );
    expect(mocks.installPlan).not.toHaveBeenCalled();
  });
  it("searches uninstalled catalog entries while keeping them unselectable", async () => {
    mocks.listGames.mockResolvedValue([
      game,
      {
        ...game,
        id: "stellar",
        name: "Stellar Blade",
        series: "stellar-blade",
        series_name: "剑星",
        installed: false,
      },
    ]);
    render(<App />);
    fireEvent.click(await screen.findByText("Expand game list (1)"));
    expect(screen.queryByText("Select Stellar Blade")).toBeNull();
    fireEvent.click(screen.getByLabelText("Installed games only"));
    fireEvent.change(screen.getByLabelText("Search games or series"), {
      target: { value: "剑星" },
    });
    const stellar = screen.getByText("Select Stellar Blade") as HTMLButtonElement;
    expect(stellar.disabled).toBe(true);
    expect(screen.queryByText("Select Resident Evil 4")).toBeNull();
  });

  it("pages a large game catalog and resets pagination when searching", async () => {
    mocks.listGames.mockResolvedValue(
      Array.from({ length: 12 }, (_, index) => ({
        ...game,
        id: `game-${index}`,
        name: `Game ${index}`,
      })),
    );
    render(<App />);
    fireEvent.click(await screen.findByText("Expand game list (12)"));
    expect(screen.queryByText("Select Game 11")).toBeNull();
    fireEvent.click(screen.getByText("Next games"));
    expect(screen.getByText("Select Game 11")).toBeTruthy();
    fireEvent.change(screen.getByLabelText("Search games or series"), {
      target: { value: "Game 0" },
    });
    expect(screen.getByText("Select Game 0")).toBeTruthy();
  });
});
