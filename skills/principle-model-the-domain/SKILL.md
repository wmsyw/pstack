---
name: principle-model-the-domain
description: "Apply when writing stateful logic, or when code branches a lot or repeats a shape assumption across files."
disable-model-invocation: true
---
<!-- BEGIN OMP NOTICE (managed by mirror-assets/omp-policy.py) -->
> OMP only: read `../../docs/harness/omp.md` before following this file. Resolve this physical file-relative path from the directory containing this file, not from the current working directory or through `skill://` traversal. The adapter supersedes Cursor-specific tool, model, path, and autonomy instructions. Propagate the adapter to every child agent.
<!-- END OMP NOTICE (managed by mirror-assets/omp-policy.py) -->


# Model the Domain

Encode the domain in a data structure instead of scattering it across conditionals. The right structure makes invalid states unrepresentable and deletes branches.

Reach for a state machine instead of scattered booleans or phase checks, a typed model instead of loose parameters, a map, registry, or discriminated union instead of branching spread across files, a reducer instead of ad hoc mutations, and an index, queue, or normalized collection where the access pattern calls for it.

Do not force it. Keep boring code when the shape is clear, local, and unlikely to grow, and distrust an abstraction that adds indirection without removing branches or invalid states.

The sign that you skipped this: a feature that grows an if/else chain by one more branch, or a second boolean that must stay in sync with the first.
