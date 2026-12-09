import { readFileSync } from "node:fs";
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

export default function (pi: ExtensionAPI) {
  const { spinnerVerbs }: { spinnerVerbs: { verbs: string[] } } = JSON.parse(
    readFileSync(new URL("../verbs.json", import.meta.url), "utf8"),
  );

  pi.on("agent_start", (_event, ctx) => {
    if (ctx.mode !== "tui") return;

    const verb = spinnerVerbs.verbs[Math.floor(Math.random() * spinnerVerbs.verbs.length)];
    if (verb) ctx.ui.setWorkingMessage(`${verb}…`);
  });
}
