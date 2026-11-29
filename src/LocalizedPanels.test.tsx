import { fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { game, job, mocks } from "./test/AppHarness";
import { GamePanel } from "./GamePanel";
import { JobPanel } from "./JobPanel";
import { UpdatePanel } from "./UpdatePanel";
import { setUiLanguage } from "./i18n";
import type { RunAction } from "./types";

const run: RunAction = async (_label, operation, onSuccess) => {
  const result = await operation();
  onSuccess?.(result);
  return result;
};
afterEach(() => setUiLanguage("en"));

describe("Chinese panels after the startup locale is selected", () => {
  it("keeps the original game counters and leaves the user's game title untouched", () => {
    setUiLanguage("zh");
    const namedGame = { ...game, name: "User’s 游戏 {0}" };
    render(<GamePanel games={[namedGame]} selected="" busy={false} onSelect={vi.fn()} onRefresh={vi.fn()} />);
    expect(screen.getByText("当前筛选匹配 1 个游戏 · 已安装 1 个")).toBeTruthy();
    fireEvent.click(screen.getByRole("button", { name: "展开游戏列表（1）" }));
    expect(screen.getByRole("button", { name: "选择 User’s 游戏 {0}" })).toBeTruthy();
    expect(screen.getByRole("button", { name: "重新扫描 Steam 游戏" })).toBeTruthy();
  });

  it("evaluates job phase labels when rendered, after module import", () => {
    setUiLanguage("zh");
    render(<JobPanel jobs={[{ ...job, phase: "queued", name: "Original MOD name", bytes_total: 0, bytes_done: 0 }]} games={[game]} busy={false} run={run} onJob={vi.fn()} />);
    fireEvent.click(screen.getByRole("button", { name: "展开下载与安装任务（1）" }));
    expect(screen.getByText("Original MOD name · 排队中")).toBeTruthy();
    expect(screen.getByRole("button", { name: "取消“Original MOD name”" })).toBeTruthy();
  });

  it("localizes a delayed fixed update error", async () => {
    setUiLanguage("zh");
    mocks.getUpdateStatus.mockRejectedValue(new Error("private transport message"));
    render(<UpdatePanel busy={false} run={run} />);
    expect(await screen.findByRole("alert")).toHaveProperty("textContent", "无法读取更新状态，请重新打开插件后重试。");
    expect(document.body.textContent).not.toContain("private transport message");
  });
});
