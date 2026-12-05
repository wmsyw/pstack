---
name: swarm
description: "Fan out N parallel workers, drain them, and return one report. Use for /swarm, 'swarm this', or parallel coverage, races, gauntlets, and exploration."
disable-model-invocation: true
---

# Swarm

## Oh My Pi (omp)

In omp, if **poteto-mode** is installed, first read `skill://poteto-mode/references/omp.md` and obey its canonical mappings instead of the generic harness instructions, Cursor fields, or model strings. If that optional adapter is unavailable, continue with this section's standalone omp instructions and default agent reasoning behavior. Do not require **poteto-mode**, install it automatically, or substitute a repository-relative docs path.

Read role labels from `<active-agent-dir>/pstack-models.md`, not `~/.agents/pstack-models.md`. Use the running omp session's active agent directory, honoring profiles and `PI_CODING_AGENT_DIR`; its default is `~/.omp/agent`. If the active directory cannot be established, treat setup as unavailable rather than guessing another profile's settings. Use the generated native `pstack-swarm` agent for `swarm workers`, or an explicitly operator-approved available native agent for each model-race arm. Do not invent agents, translate Cursor model slugs, or pass a `model` field. Generated `auto` and `inherit-parent` agents have no model field and follow omp's effective default routing.

Without setup or an available configured worker, omit `agent` to inherit the default available worker. Name substitutions, report actual routing, and state that neither distinct model arms nor vendor diversity is guaranteed. If a race requires distinct models or vendors, verify the effective routing or report that comparison unavailable rather than relabeling identical workers.

For each independent fan-out, use **one** native `task` call with shared `context` and `tasks[]`. Every item has a complete `task` and `solutionSpace` describing the open decisions rather than the workload, an optional unique `name`, and `agent` only when choosing an available native agent. Do not pass `subagent_type`, `environment`, `run_in_background`, `cloud_base_branch`, `readonly`, or unsupported isolation or working-directory flags. Results auto-deliver; never poll. Use `wait` only when blocked on your own dispatched work.

For analytical review, choose `reviewer` or a full-capability general agent instructed not to edit. Use `scout` only to locate unknown files, not for broad judgment. For writing workers, assign disjoint writable paths or have the parent create separate worktrees for overlapping race arms. Every brief names the exact working directory and allowed paths and tells the worker to work there; a brief does not change the task tool's checkout automatically.

## Start

Open a todolist with one entry per phase before launching anything.

1. Frame
2. Fan out
3. Aggregate
4. Report

## Phase A: Frame

In omp, step 3 means selecting `pstack-swarm` from the active-agent-directory `swarm workers` mapping or naming each race arm's explicit operator-approved native agent. Missing setup uses the omitted-agent default with the routing limitations stated above. Use the agent's configured model and reasoning behavior, not Cursor fields or model-slug fallbacks. The model-selection rule in step 3 below applies outside omp.

1. State the done predicate and the artifact or report the swarm must return.
2. Choose the shape. Partition into slices, race N workers on identical briefs, or mix both. For a race or mixed shape, declare `first pass`, `rank all`, or `best-of` before spawning.
3. Pick the worker model from the `swarm workers` line in the pstack settings file (`~/.cursor/rules/pstack-models.mdc` in Cursor, `~/.claude/rules/pstack-models.md` in Claude Code, `~/.agents/pstack-models.md` in other harnesses). If the file or that line is missing, use `claude-opus-5-5-high-fast`. For `auto` or `inherit-parent`, omit `model` so the workers run on the parent model. If your subagent tool rejects a slug, use the default and say so. If it rejects the default, use the closest valid slug of the same family from its error message or your harness's model list. For a model race, name each arm's model up front. Pick each subagent's reasoning level for the job, per the Subagents section of the **poteto-mode** skill.
4. Give each worker its own writable output when it writes. When workers verify or measure commits, each brief names the exact SHAs. A measurement brief also names the method (sample count, what one sample is, order). The worker records both in its result.

## Phase B: Fan out

**Oh My Pi.** Spawn all N independent workers in **one** native `task` call with shared `context` and a `tasks[]` item per worker. Select `agent: "pstack-swarm"` or each arm's explicit approved native agent; omit `agent` for a default-worker substitution. Every item includes its self-contained `task`, `solutionSpace`, exact working directory, assigned paths, and report contract. Do not send cloud or local environment flags; omp workers use the parent's checkout unless their briefs direct them to parent-created worktrees.

**Cursor.** Spawn all N workers in one message with `subagent_type: generalPurpose`, `environment: "cloud"`, `run_in_background: true`, and the step 3 model, left unset for `auto` or `inherit-parent`. Use `environment: "local"` only when the worker needs access to something on the user's computer.

In Cursor, when a worker must start from a non-default pushed branch, pass `cloud_base_branch`.

**Other harnesses, except omp.** These parameters belong to Cursor's `Task` tool, and `environment: "cloud"` runs a Cursor cloud agent. In another harness, use its subagent tool: `Agent` in Claude Code (`subagent_type: general-purpose`), `task` in OpenCode (`subagent_type: general`), `spawn_agent` in Codex. Workers run locally there, so give each one its own worktree or output path. Keep the brief and the model. Drop parameters your tool doesn't have. If your harness has no subagent tool, as in Pi without an extension, run the workers yourself, one after another.

Every brief stands alone. Include the goal, scope, exact slice or race arm, how to verify, and what to report. Reports use `PASS`, `ISSUES`, or `BLOCKED` with evidence. A worker that can prove a defect reports `ISSUES` and lists every issue it can prove, not only the first.

If a worker drops out, proceed with N-1 and note it.

## Phase C: Aggregate

Read the terminal results. Drop a result that does not record the SHAs and method its brief names, and respawn that worker once. After a second miss, record a gap. A gap does not count as a pass. For coverage, every required slice needs a result. For a race, apply the selection rule declared up front. Use first pass, rank all, or best-of. Do not paste raw worker dumps.

## Phase D: Report

Return one consolidated in-chat report with a result table, issue one-liners, gaps or dropouts, and the race rule when used.
