# Agent Skills

This catalog covers the 10 active skills under `skills-market/agents/`.

| Skill | Category | Focus |
| --- | --- | --- |
| [`assumption-to-continue`](../../skills-market/agents/guidelines/assumption-to-continue/SKILL.md) | guidelines | State reasonable, reversible assumptions and continue in-scope work |
| [`claude-code`](../../skills-market/agents/claude-code/SKILL.md) | agent | Delegate an explicitly requested task to Claude Code CLI, monitor it and review the result |
| [`codex`](../../skills-market/agents/codex/SKILL.md) | agent | Delegate an explicitly requested task to the Codex CLI and inspect its result |
| [`codex-backup`](../../skills-market/agents/workflows/codex-backup/SKILL.md) | workflows | Back up local Codex chats to a private GitHub repository from macOS, Linux, Windows, or WSL |
| [`handoff`](../../skills-market/agents/workflows/handoff/SKILL.md) | workflows | Write a compact temporary conversation handoff for another agent |
| [`leader`](../../skills-market/agents/workflows/leader/SKILL.md) | workflows | Turn an idea into an agent brief or `/goal` prompt with scope and acceptance checks |
| [`linux-codex-backup`](../../skills-market/agents/workflows/linux-codex-backup/SKILL.md) | workflows | Back up Linux Codex history with verified yiru-linux paths and diagnose Linux backup jobs |
| [`macos-codex-backup`](../../skills-market/agents/workflows/macos-codex-backup/SKILL.md) | workflows | Locate macOS Codex history, back up chats, and diagnose Mac-specific backup jobs |
| [`mcp-builder`](../../skills-market/agents/mcp/mcp-builder/SKILL.md) | mcp | Build or change an MCP server that exposes a specific service or workflow through tools, resources or prompts |
| [`ub-mode`](../../skills-market/agents/guidelines/ub-mode/SKILL.md) | guidelines | Apply the reduced engineering principles when the user explicitly invokes ub-mode or requests them |

## Pair Leader with Handoff

> Use `$leader` together with `$handoff` to turn this idea into a task brief and prepare a handoff for the next agent.

`$leader` defines the assignment. `$handoff` captures the brief and verified
session state in a temporary file when you request a transfer. For a brief
alone, use `$leader`.

Leader is an English adaptation of [KKKKhazix’s original skill](https://github.com/KKKKhazix/khazix-skills/tree/d7d6b2b20e6372e9be012d57897b7113d49b4f96/leader)
under the [MIT license](../../skills-market/agents/workflows/leader/LICENSE.md).
