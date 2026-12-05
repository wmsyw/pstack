---
name: how
description: "Use for \"how does X work\", code walkthroughs before changing something, and placement / ownership / layering questions (\"where should this live\", \"which package owns this\", \"is this the right layer\"). Explains subsystem architecture, runtime flow, onboarding mental models. Use why for motivation."
disable-model-invocation: true
---

# How

Explore the codebase to answer "how does X work?" questions.

In Oh My Pi (omp), invoke `/skill:how`. If **poteto-mode** is installed, first read `skill://poteto-mode/references/omp.md`; that adapter governs OMP routing before the generic harness instructions below. If it is not installed, use this skill's standalone OMP route below.

If the scope is ambiguous, state your interpretation and explore. The user can redirect.

## 1. Explain

### Oh My Pi (omp)

Use a batched `task` call, even for one item. Omit `agent` for the default general worker and make the assignment read-only in its prompt; there is no `readonly` task field. Replace the example context with the actual user question and scope:

```json
{
  "context": "Question: how does the requested subsystem work? Scope: the caller's named files or subsystem.",
  "tasks": [
    {
      "task": "Explore the scoped codebase and explain its architecture, runtime flow, ownership, and a useful mental model for a senior engineer unfamiliar with this area. This is a read-only assignment: do not edit files.",
      "solutionSpace": "Architecture and ownership are unknown; explain existing behavior, not an implementation."
    }
  ]
}
```

Use `scout` only for unknown-file exploration, not for the architectural analysis or explanation. Do not pass `subagent_type`, `readonly`, or `model`. Results auto-deliver; never poll. Use `wait` only when blocked with nothing else to do. If a delivered result points to `agent://<id>` for the full explanation, read that artifact before presenting it.

### Other harnesses

Spawn one read-only general-purpose subagent that explores and explains in one pass: `Task` with `subagent_type: generalPurpose` and `readonly: true` in Cursor, `Agent` in Claude Code (`subagent_type: general-purpose`), `task` in OpenCode (`subagent_type: general`), `spawn_agent` in Codex. If your harness has no subagent tool, as in Pi without an extension, do the exploring and writing yourself. Give it the user's question and this brief:

> You are writing an architectural explanation for a senior engineer. Explore the codebase and write an explanation that a senior engineer unfamiliar with this area could read and walk away with a solid mental model. They should understand the architecture well enough to start working in it confidently. You have read-only access to the codebase.

## 2. Present

Present the subagent's output. Light edits for clarity or context from the conversation are fine. Do not substantially rewrite it.
