---
name: principle-guard-the-context-window
description: "Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads."
disable-model-invocation: true
---
<!-- BEGIN OMP NOTICE (managed by mirror-assets/omp-policy.py) -->
> OMP only: read `../../docs/harness/omp.md` before following this file. Resolve this physical file-relative path from the directory containing this file, not from the current working directory or through `skill://` traversal. The adapter supersedes Cursor-specific tool, model, path, and autonomy instructions. Propagate the adapter to every child agent.
<!-- END OMP NOTICE (managed by mirror-assets/omp-policy.py) -->


# Guard the Context Window

**Why:** Context overflow degrades reasoning quality, creates compression artifacts, and halts progress.

**Pattern:**
- **Size phases and cap scope.** Limit files per phase, set turn budgets, account for mechanism costs.
