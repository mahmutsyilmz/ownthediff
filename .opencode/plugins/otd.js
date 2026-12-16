import { execFileSync } from "node:child_process"
import { existsSync } from "node:fs"
import { join } from "node:path"

// OpenCode uses plugin callbacks instead of hooks.json. Keep policy in Python.
export const OwnTheDiff = async ({ directory }) => {
  function hint(hook_event_name, fields = {}) {
    if (!existsSync(join(directory, ".otd", "selected"))) return
    try {
      const result = execFileSync("python3", ["-I", "-B", ".agents/skills/otd/hooks.py"], {
        cwd: directory, windowsHide: true, timeout: 5000, encoding: "utf8",
        input: JSON.stringify({ hook_event_name, cwd: directory, ...fields }),
        stdio: ["pipe", "pipe", "ignore"],
      })
      return result && JSON.parse(result).hookSpecificOutput.additionalContext
    } catch {
      // The skill can still resume manually when Python is unavailable.
    }
  }

  return {
    "chat.message": async (_, { parts }) => {
      const prompt = parts.filter(p => p.type === "text" && !p.synthetic).map(p => p.text).join(" ")
      const text = hint("UserPromptSubmit", { prompt })
      if (text) parts.push({ type: "text", text, synthetic: true })
    },
    "tool.execute.after": async ({ tool, args }, result) => {
      if (!["edit", "write", "apply_patch", "multiedit"].includes(tool)) return
      const text = hint("PostToolUse", { tool_input: args })
      if (text) result.output += "\n" + text
    },
    "experimental.session.compacting": async (_, { context }) => {
      const text = hint("SessionStart")
      if (text) context.push(text)
    },
  }
}
