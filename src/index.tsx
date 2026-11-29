import { definePlugin } from "@decky/api";
import { staticClasses } from "@decky/ui";
import { FaPuzzlePiece } from "react-icons/fa";
import { App } from "./App";
import { LocaleGate } from "./LocaleGate";
export default definePlugin(() => ({
  name: "DeckyMods",
  titleView: <div className={staticClasses.Title}>DeckyMods</div>,
  content: <LocaleGate><App /></LocaleGate>,
  icon: <FaPuzzlePiece />,
  // Native file pickers temporarily hide QAM. Preserve the pending result owner.
  alwaysRender: true,
}));
