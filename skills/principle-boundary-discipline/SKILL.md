---
name: principle-boundary-discipline
description: "Apply when wiring validation, error handling, or framework adapters. Concentrate guards at system boundaries (CLI, config, network, external APIs); trust internal types and keep business logic in pure functions."
disable-model-invocation: true
---
<!-- BEGIN OMP NOTICE (managed by mirror-assets/omp-policy.py) -->
> OMP only: read `../../docs/harness/omp.md` before following this file. Resolve this physical file-relative path from the directory containing this file, not from the current working directory or through `skill://` traversal. The adapter supersedes Cursor-specific tool, model, path, and autonomy instructions. Propagate the adapter to every child agent.
<!-- END OMP NOTICE (managed by mirror-assets/omp-policy.py) -->


# Boundary Discipline

Validate, narrow types, and handle errors where data crosses a system boundary (CLI args, config files, external APIs, network). Inside, trust the types: no re-validation and no redundant nil checks. Parse raw data into domain types at the boundary, and keep transport and framework types out of the public surface. Business logic lives in pure functions with no framework dependencies. The shell that calls them is thin.

Two tests. Is this data crossing a boundary right now? If not, the validation is redundant. Can this be a pure function the shell just calls? If yes, extract it.
