---
name: principle-fix-root-causes
description: "Apply when debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate."
disable-model-invocation: true
---
<!-- BEGIN OMP NOTICE (managed by mirror-assets/omp-policy.py) -->
> OMP only: read `../../docs/harness/omp.md` before following this file. Resolve this physical file-relative path from the directory containing this file, not from the current working directory or through `skill://` traversal. The adapter supersedes Cursor-specific tool, model, path, and autonomy instructions. Propagate the adapter to every child agent.
<!-- END OMP NOTICE (managed by mirror-assets/omp-policy.py) -->


# Fix Root Causes

Fix the fault, not the place where it surfaced. The root cause is the first place the system did something it should not do, or failed to handle a state it should handle.

- Reproduce first. Ask "why" until the answer is a wrong decision in the code. When stuck, instrument and read the actual state.
- Ask whether the state that triggered the symptom is legitimate. If it is, handle it where the code broke. If it should never exist, a check there hides the bug, so find what produced it. Guards, retries, swallowed errors, clamped values, and discarded state are the usual ways to hide a bug.
- Fix the pattern, not the instance. Find every place with the same fault.
- If the deciding fact took a deep dig, propose the cheap, always-on signal that would have shown it at first look.
