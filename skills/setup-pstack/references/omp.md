# Setup pstack on Oh My Pi

This is the complete OMP branch of **setup-pstack**. Follow it, including its optional offers, then return; do not run the generic setup steps. First read `skill://poteto-mode/references/omp.md`, which governs every routed pstack skill and playbook in OMP. Use `/skill:setup-pstack` for interactive invocation and `skill://setup-pstack/references/omp.md` for programmatic reads. Keep all referenced assets inside their own installed skill; do not depend on repository `docs/` or relative traversal between installed skills.

The OMP setup branch requires **poteto-mode** to be installed and reachable, including its worker file and OMP reference; setup-pstack alone is not a standalone routing package. If either required asset cannot be read, report the missing dependency and stop before generating agents. Do not install dependencies or substitute repository-relative paths without the user's authorization.

## Contract and authority

Setup makes routing real by writing native agent definitions, not by suggesting models in prose. With the user's explicit setup approval, write only:

- `<active-agent-dir>/pstack-models.md`: a plain Markdown role table, budget, and routing paths.
- `<active-agent-dir>/agents/pstack-*.md`: the specific generated agents listed below.

Do not write `config.yml`, `models.yml`, auth files, `RULES.md`, `AGENTS.md`, project settings, plugin state, or another harness's settings. Do not enable `task.perCallModel`, alter approval or spawn policy, add provider credentials, log in, refresh provider auth, or send a trial inference/API request. Repository adaptation or installation instructions alone do not authorize this user-directory setup.

Without setup, omit `agent` for the default general worker. That uses the current dispatch's default agent and operator routing, usually the bundled `task`; it is not a guaranteed provider, exact parent model, or vendor-diverse panel. Merely writing `pstack-models.md` cannot route a task. Once configured, dispatch by the generated agent name; never pass a per-call `model` to implement this table.

OMP's authoritative references are `omp://skills.md`, `omp://task-agent-discovery.md`, `omp://context-files.md`, `omp://config-usage.md`, `omp://settings.md`, `omp://plugin-manager-installer-plumbing.md`, and `omp://tools/task.md`. Consult the relevant reference if live CLI or task schemas differ; do not invent fields or settings.

## 1. Resolve the active native directory

Use the documented read-only command `omp config path` to obtain the **active agent directory**, not a config filename. Run CLI help before a command's first use when your tool policy requires it. Use the same working directory, environment, known `--profile <name>`, relevant explicit `--config` overlays, and extension discovery context as this session for subsequent model enumeration. The directory command itself needs no config-content read.

`~/.omp/agent` is only the default shorthand. `PI_CONFIG_DIR` changes the native OMP user root. `PI_CODING_AGENT_DIR` replaces the whole default-profile agent directory; named profiles ignore that override. A named profile normally uses `<native-user-root>/profiles/<name>/agent`. An explicit `--profile` wins; `OMP_PROFILE` wins whenever defined, including empty, over legacy `PI_PROFILE`; empty, whitespace, or `default` selects the default profile. XDG data/cache/state relocation does not relocate the settings directory returned by `config path`.

Use the command's returned path, not a hand-built environment formula, an existing directory, the skill installation location, or a profile guessed from saved files. If this session's CLI-selected profile or host-specific directory is not visible to subprocesses, do not assume the subprocess's default is this session's root. If the live tools cannot safely establish the session's active directory, ask only for that missing key input: the active profile or absolute active agent directory. Do not inspect secret-bearing config contents to discover it.

Read only the existing `pstack-models.md` and relevant native agent Markdown files under the resolved root. If the native discovery provider is disabled, the generated files cannot govern dispatch; explain the limitation rather than changing provider settings.

## 2. Enumerate actual selectable models

Run `omp models ls --json` with the session's known profile/context. This lists available chat models; do not replace it with `--kind all`, an unfiltered catalog, a marketing model name, old Cursor slugs, or a filesystem search for keys. Preserve exact `provider/id` identities, including provider-qualified model ids containing `/`, `:`, or other punctuation. Only append a thinking suffix `:level` when native metadata confirms that level is supported for that exact model. A literal catalog id wins over treating its final colon as a suffix.

Use the actual returned schema and supported-effort metadata, not guessed JSON field names. If listing lacks the effort metadata needed for a choice, consult documented native model metadata/help or the session's existing model picker metadata, without making an inference probe. If the tools still cannot establish a selector or its supported levels, ask for that missing model/level information; do not silently assume `xhigh` or rewrite the id with a regex. Do not call `omp models refresh` or a provider endpoint as part of setup.

Distinguish **catalog/availability** from **tool routing authorization**. Even a selectable model does not grant permission to send `task.model`; credentials and catalog membership grant nothing to that field. Setup uses user-approved native agents with their `model` frontmatter, then selects them with `agent`. Leave the existing per-call-model policy untouched. CLI availability is not proof that an inference request will succeed later; report metadata-based availability without claiming an API test.

Offer only selectors confirmed in this active context plus the aliases `inherit-parent` and `auto`. Both aliases omit the generated agent's `model` field. They inherit normal operator routing, including any existing exact-name agent override, rather than forcing a literal model named `auto` or `inherit-parent`.

## 3. Load and preserve current choices

Load the resolved root's existing role table and budget before proposing changes. The exact roles are:

| Role label in `pstack-models.md` | Generated native agent |
| --- | --- |
| `feature, refactoring` | `pstack-code` |
| `bug-fix` | `pstack-bug-fix` |
| `perf-issue` | `pstack-perf` |
| `hillclimb` | `pstack-hillclimb` |
| `judgment and prose` | `pstack-judgment` |
| `swarm workers` | `pstack-swarm` |
| `arena runners` | `pstack-arena-1` through `pstack-arena-N` |
| `arena cross-judge pool` | `pstack-cross-judge-1` through `pstack-cross-judge-N` |
| `interrogate reviewers` | `pstack-interrogate-1` through `pstack-interrogate-N` |

Preserve every existing supported selector, explicitly selected effort, alias spelling, panel order/count, and budget on rerun unless the user changes it. Do not migrate Gemini, Grok, Fable, Opus, `-fast`, or `# defaults` values using the generic Cursor regexes. Do not auto-import `~/.agents/pstack-models.md` or another profile's file. If the user explicitly requests migration, show the source choices and map them to actual native selectors for confirmation; unavailable/ambiguous entries require a choice, never an invented replacement.

For a missing table, propose `auto` for each singleton, `auto, auto` for `arena runners` (Arena requires at least two contestants), and a one-entry `auto` list for each other panel, with `large` as a proposed budget, not a silently saved default. The cross-judge `auto` seat is explicitly ineligible for cross-vendor judgment; it does not promise a diverse panel. The user can choose real models or more seats. A missing role in an existing table proposes the same role-specific inheritance fallback without resetting other roles. If a saved arena list has fewer than two entries, preserve and flag it for an explicit seat-count choice rather than silently adding a contestant. Keep unavailable saved choices visible and marked as needing a decision, rather than substituting a new model. Retired/unknown role lines are not active routes: show them and obtain approval before dropping them. Preserve unrelated prose/comments when updating a pre-existing table; replace a whole file only when it is entirely setup-owned or the user approved replacement.

Compare existing generated agents with the role table before writing. Save each generated file's SHA-256 in a table comment `# agent-sha256: <agent-name> = <hex-digest>`; the digest covers the complete UTF-8 file bytes, including frontmatter and the ownership marker. On rerun, compare the current bytes with that saved digest to distinguish unchanged generated content from subsequent edits. If an owned agent diverges, surface the conflict and preserve the edit until the user chooses which version to keep. If the digest is absent, treat modification status as unknown and request explicit replacement/removal approval rather than claiming the file is unmodified. A marker proves setup ownership, not that later user edits can be discarded. Record the digest of the final approved bytes when saving the table.

## 4. Budget and complete-table approval

Budget is a **supported-effort ceiling**, never a spending limit or a promise about token usage:

- `large — xhigh reasoning`: at most `xhigh`.
- `medium — high reasoning`: at most `high`.
- `small — medium reasoning`: at most `medium`.

For a newly chosen real model, use its highest supported explicit level at or below the chosen ceiling, on the order `minimal < low < medium < high < xhigh`. Do not invent a missing level, select `max`, or rename a provider/model id. Keep an explicitly chosen lower supported level. For example, a model supporting only `low` and `high` maps `small` to `low`, not an invented `medium`.

On rerun with an unchanged budget, preserve the exact saved supported selector and effort; do not upgrade it to a newer highest level. An explicit budget reduction clamps only levels above the new ceiling, to the highest supported level below it. Raising the budget does not upgrade preserved explicit efforts unless the user requests that change. Show every proposed effort change before approval. If a model has no controllable reasoning surface, keep the exact unsuffixed selector and label the budget as not enforceable for that seat. If a reasoning model has no supported level under the ceiling, mark it unresolved and ask for another model or a knowingly chosen inheritance alias. Do not write an unsupported suffix or silently route above the ceiling.

Aliases keep their spelling and omit both `model` and `thinking-level`; their effort follows the live operator's normal task policy, so this table cannot enforce the chosen ceiling for them. State this in the approval table and saved comments.

Use OMP's HTML `ask` tool (`{ "html": "<form>…</form>" }`) when available. Ask only about materially different budgets, model choices, unresolved selectors, panel counts/order, ownership conflicts, or the missing active directory. If the user supplied the budget/models already, do not ask those questions again. Show all nine roles, each exact selector and actual supported effort, aliases/inheritance limitations, every panel's ordered seats, target paths, and all overwrite/removal decisions. Then request explicit approval of the **complete resolved table and writes**. One form can collect choices and approval when it already shows their complete resulting table; if changes alter that table, show the revised table before writing. Do not treat preselected form values, a timeout, cancellation, or an unanswered prompt as approval.

In headless mode or when interactive `ask` is unavailable, use explicit user choices/approval already supplied in the request. Otherwise report the proposed table and missing decisions and stop **before all writes**. A bare `/skill:setup-pstack` or vague "set it up" is not confirmation of new model/budget choices. Do not save defaults merely because there is nobody to ask.

Panel lists are ordered, and alias entries count as seats. Arena runners and interrogate reviewers run one worker per entry. Arena cross-judge pool is an ordered set of candidate agents; Arena selects one eligible judge, not a fan-out over the pool. Only a known different **model vendor** qualifies for cross-judging; two Claude families are one vendor, and two gateways/providers can serve the same vendor. Derive vendor identity from confirmed native model metadata, not the provider prefix alone. Aliases and unknown vendor identities cannot establish vendor diversity and are ineligible for a cross-vendor judge. If no eligible seat exists, report that limitation; never manufacture another vendor's model or silently judge with the parent. Real vendor diversity depends on actual available chosen models.

## 5. Generate owned native agents

Generate exactly the six singleton agents and one seat agent per entry of each approved panel list, with one-based contiguous seat numbers. Filenames match the native names exactly: `<agents-dir>/<agent-name>.md`. All files require `name`, nonempty `description`, and a useful worker system-prompt body. Keep unrestricted native tools by omitting `tools`; do not create a second restrictive tool convention.

For each real selector, include a **quoted YAML string** `model` with that exact confirmed selector and supported suffix, not a fuzzy pattern, role alias, array, fallback list, Cursor slug, or placeholder. Quote/escape with a YAML serializer or a valid JSON-style YAML string, so punctuation remains literal. Do not add a coarse task `effort` field that can override the pinned selection. For aliases, omit the `model` line entirely and omit `thinking-level`; never write `model: auto` or `model: inherit-parent`.

Template (replace the angle-bracket fields with approved values before writing; the `model` line is absent for aliases):

```markdown
---
name: <generated-agent-name>
description: <nonempty description of this role or panel seat>
model: "<exact-confirmed-provider/id:level>"
---
<!-- pstack setup-pstack generated omp agent v1 -->
Read skill://poteto-mode/worker.md before anything else.
Read skill://poteto-mode/references/omp.md next; its OMP tool, routing, and approval rules govern all generic pstack instructions.
Read skill://poteto-mode and apply its relevant principles and playbook for the assigned role.
Work for the operator on the complete delegated assignment. Respect the parent's scope, ownership, and explicit verification bar; do not add gates or perform consequential actions beyond the operator's authorization.
Read any additional named pstack skill through skill:// before using it. Do not depend on repository-relative files outside an installed skill.
Return the requested artifact or result and concrete evidence, distinguishing completed work from unrun verification. Do not dispatch children or widen scope unless the assignment and live spawn policy allow it.
```

Add a short role-specific instruction: implementation for `pstack-code`, diagnosis and root-cause repair for `pstack-bug-fix`, measured performance work for `pstack-perf`, bounded objective-driven optimization for `pstack-hillclimb`, independent judgment/prose for `pstack-judgment`, the assigned disjoint work slice for `pstack-swarm`, an independent contestant for arena runners, independent cross-judgment for cross-judge seats, and independent design review for interrogate seats. A panel judge must not edit the candidate unless the assignment expressly authorizes edits. All seats read worker and poteto instructions through `skill://`; no absolute plugin-cache path or `../../docs` dependency.

Before writing, inspect only the exact target Markdown files and existing setup-marked panel files in this agent directory. The body marker above is setup's ownership evidence. A filename beginning `pstack-` is not ownership evidence. An unmarked same-named agent, a symlink escaping the approved directory, or another conflicting owner must be left alone unless the user explicitly approves that exact replacement. Explain the collision and pause affected writes rather than silently choosing a different name the routing adapter will not use.

Reconcile the approved set idempotently: update owned, unmodified generated files whose approved contents change; create missing approved files; leave byte-identical files alone. After a panel shrinks, remove **only** old files with the ownership marker, matching that exact panel's one-based seat-name pattern, and absent from the new approved seat set. Include those exact stale-seat paths in the approval. Never broad-delete `pstack-*`, delete unmarked files, remove unrelated agents, remove another profile's seats, or remove a hand-edited stale seat without explicit confirmation. Preserve the user's role choices while changing the seat files.

Write/update agents first, remove only approved stale owned seats, and save the role table after the complete desired agent set exists. If any filesystem operation fails, report exact partial state and do not claim setup complete. Do not save a table that falsely says missing/conflicted agents have been installed. A rerun must converge from that partial state without resetting choices.

## 6. Save the plain role table

`pstack-models.md` has **no YAML frontmatter** and is not an always-applied rule. The OMP routing adapter reads it and dispatches the native agent files. Save the exact role labels above, approved role values, and comments recording the active paths and generated agent names. Panel values are comma-space-separated exact selectors/aliases in seat order; singleton roles have one value. Do not split provider/model ids at internal colons or strip their provider.

Shape for an explicitly approved inheritance-only table (replace paths with the resolved absolute paths and use the user's actual approved budget/choices):

```text
# pstack model configuration for Oh My Pi.
# Written by setup-pstack OMP adapter v1.
# Aliases auto/inherit-parent omit model and thinking-level; operator routing/effort applies.
# Real values are exact available native selectors with supported effort at or below the budget.
# budget: large (xhigh)
# agent-dir: <absolute-active-agent-dir>
# agents-dir: <absolute-active-agent-dir>/agents
feature, refactoring: auto
bug-fix: auto
perf-issue: auto
hillclimb: auto
judgment and prose: auto
arena runners: auto, auto
arena cross-judge pool: auto
swarm workers: auto
interrogate reviewers: auto
# agent: feature, refactoring = pstack-code
# agent: bug-fix = pstack-bug-fix
# agent: perf-issue = pstack-perf
# agent: hillclimb = pstack-hillclimb
# agent: judgment and prose = pstack-judgment
# agent: swarm workers = pstack-swarm
# agents: arena runners = pstack-arena-1, pstack-arena-2
# agents: arena cross-judge pool = pstack-cross-judge-1
# agents: interrogate reviewers = pstack-interrogate-1
```

The comments report the actual generated names/paths; role labels, not comments, hold model choices. Also write one `# agent-sha256: <agent-name> = <actual-sha256>` comment per generated file, using the actual complete bytes written or explicitly retained; never save a placeholder digest. Preserve an unchanged table on rerun. Do not write generic `# defaults: 3` migrations into this OMP file.

## 7. Report and dispatch

Report the resolved table path, active profile/root, every generated agent name and path, unchanged files, replaced files, and exactly which stale owned seats were removed. Explain that native files are rediscovered on the next dispatch; a stale tool-description roster need not require a restart. Do not spawn an inference probe simply to verify setup.

A configured task uses the real native `agent`:

```json
{
  "context": "The operator's goal, repository scope, shared contracts, and verification bar.",
  "tasks": [
    {
      "name": "Implement",
      "agent": "pstack-code",
      "task": "Complete the assigned implementation slice and return concrete results.",
      "solutionSpace": "One specified implementation; names and behavior are given."
    }
  ]
}
```

Use `pstack-bug-fix`, `pstack-perf`, `pstack-hillclimb`, `pstack-judgment`, or `pstack-swarm` for those singleton roles, and the exact numbered seat agent for each panel entry. `name` is the run/IRC id, not model routing. Put `agent` inside each `tasks[]` item; omit it only for the unconfigured default worker. Follow the current live task schema if batching is disabled. Do not add `subagent_type`, `model`, `readonly`, `run_in_background`, `resume`, or `environment` fields, poll for completion, or change settings to expose them. Results auto-deliver; use native `wait` only when blocked with no other work.

Agent model frontmatter governs normal routing, but existing `task.agentModelOverrides`, project agents with the same name, operator effort caps, spawn restrictions, hooks, and runtime auth/fallback policy can take precedence. Do not inspect secret config contents or modify those policies to force the saved route. If a known override/collision prevents the approved route, report it honestly and obtain the operator's decision. Say "configured native routing" rather than claiming every later request is guaranteed to use the saved vendor/effort.

## 8. Optional verification offers

Preserve the generic skill's optional offers without running any gates during setup:

- Check existing project skills/harness metadata for a way to drive the real app. If none exists, offer once: "want a project-local verification skill, so agents can drive the app the way a user does and prove changes work? I can generate one with /skill:create-verification-skill." On explicit yes, invoke `/skill:create-verification-skill` or read `skill://create-verification-skill`; on no, move on without pushing.
- Check for an existing project formal verification skill. If none exists, offer once: "want a formal verification skill, so agents can prove a key property of your code holds in every case in scope, not only the cases tests reach? I can generate one with /skill:create-formal-verification-skill." On explicit yes, invoke `/skill:create-formal-verification-skill` or read `skill://create-formal-verification-skill`; on no, move on without pushing.

Do not ask these offers in a headless worker, infer consent, run tests, or create either skill merely because setup succeeded. Return from the OMP branch now.
