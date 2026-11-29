import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import type { ReactNode } from "react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import type { Auth, Handler, RunAction } from "./types";

const mocks = vi.hoisted(() => ({ bindAccount: vi.fn(), disconnectAccount: vi.fn(), setNxmHandler: vi.fn(), external: vi.fn() }));
vi.mock("./rpc", () => ({ backend: mocks }));
vi.mock("@decky/ui", () => ({
  Navigation: { NavigateToExternalWeb: mocks.external },
  PanelSection: ({ children }: { children: ReactNode }) => <section>{children}</section>,
  PanelSectionRow: ({ children }: { children: ReactNode }) => <div>{children}</div>,
  ButtonItem: ({ children, disabled, onClick }: { children: ReactNode; disabled: boolean; onClick: () => void }) => <button disabled={disabled} onClick={onClick}>{children}</button>,
  TextField: ({ label, value, disabled, bIsPassword, onChange }: { label: string; value: string; disabled: boolean; bIsPassword: boolean; onChange: React.ChangeEventHandler<HTMLInputElement> }) => <label>{label}<input aria-label={label} type={bIsPassword ? "password" : "text"} value={value} disabled={disabled} onChange={onChange} /></label>,
  ToggleField: ({ label, checked, disabled, onChange }: { label: string; checked: boolean; disabled: boolean; onChange: (value: boolean) => void }) => <label>{label}<input aria-label={label} type="checkbox" checked={checked} disabled={disabled} onChange={(event) => onChange(event.target.checked)} /></label>,
}));
import { AccountPanel } from "./AccountPanel";
const auth: Auth = { connected: false, name: null, premium: false, user_id: null, error: null };
const connected: Auth = { ...auth, connected: true, name: "玩家", user_id: 1 };
const handler: Handler = { enabled: false, supported: true, previous: null, message: null };
const run: RunAction = async (_label, operation, onSuccess) => { const result = await operation(); onSuccess?.(result); return result; };
const renderPanel = (account = auth, onAuth = vi.fn()) => render(<AccountPanel auth={account} handler={handler} busy={false} run={run} onAuth={onAuth} onHandler={vi.fn()} />);
const expand = () => fireEvent.click(screen.getByRole("button", { name: "Expand Nexus account" }));
beforeEach(() => { mocks.bindAccount.mockResolvedValue(connected); });
afterEach(() => { cleanup(); vi.resetAllMocks(); });

describe("Nexus personal API key help", () => {
  it("keeps account controls folded and local import available without binding", () => {
    renderPanel();
    expect(screen.getByText("No Nexus account bound · Local archives need no login")).toBeTruthy();
    expect(screen.queryByLabelText("Nexus API Key")).toBeNull();
    expect(screen.queryByRole("button", { name: "Open Nexus API key settings" })).toBeNull();
  });
  it("opens the official API Access account tab using the exact working URL", async () => {
    renderPanel(); expand();
    fireEvent.click(screen.getByRole("button", { name: "Open Nexus API key settings" }));
    await waitFor(() => expect(mocks.external).toHaveBeenCalledWith("https://www.nexusmods.com/users/myaccount?tab=api%20access"));
  });
  it("explains ordinary membership, the personal key section, and downloading without binding", () => {
    renderPanel(); expand();
    expect(document.body.textContent).toContain("Free members can also use a personal API key");
    expect(document.body.textContent).toContain("API Access");
    expect(document.body.textContent).toContain("Personal API Key");
    expect(document.body.textContent).toContain("generate or reveal your key");
    expect(document.body.textContent).toContain("authorized applications");
    expect(document.body.textContent).toContain("scroll down");
    expect(document.body.textContent).toContain("You can import archives downloaded in your browser without binding an account");
  });
  it("submits a trimmed key and clears the masked input after successful binding", async () => {
    const onAuth = vi.fn();
    renderPanel(auth, onAuth); expand();
    const input = screen.getByLabelText("Nexus API Key") as HTMLInputElement;
    expect(input.type).toBe("password");
    fireEvent.change(input, { target: { value: "  sample-personal-key  " } });
    fireEvent.click(screen.getByRole("button", { name: "Bind account" }));
    await waitFor(() => expect(mocks.bindAccount).toHaveBeenCalledWith("sample-personal-key"));
    expect(onAuth).toHaveBeenCalledWith(connected);
    expect(input.value).toBe("");
  });
  it("never fills or renders a stored key from account status", () => {
    const statusWithUnexpectedField = { ...connected, api_key: "stored-secret-sentinel" };
    renderPanel(statusWithUnexpectedField); expand();
    expect(screen.getByText("API connected · Website sign-in is managed by the browser")).toBeTruthy();
    expect((screen.getByLabelText("Nexus API Key") as HTMLInputElement).value).toBe("");
    expect(document.body.textContent).not.toContain("stored-secret-sentinel");
    expect(document.querySelector('[value="stored-secret-sentinel"]')).toBeNull();
    expect(mocks.bindAccount).not.toHaveBeenCalled();
  });
});
