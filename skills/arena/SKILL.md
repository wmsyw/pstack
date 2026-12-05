---
name: arena
description: "Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use for /arena, 'arena this', 'throw it in the arena', or when one attempt at a non-trivial artifact would lock in the wrong shape."
disable-model-invocation: true
---

# Arena

## Oh My Pi (omp)

In omp, if **poteto-mode** is installed, first read `skill://poteto-mode/references/omp.md` and obey its canonical mappings instead of the generic harness instructions, Cursor fields, or model strings. If that optional adapter is unavailable, continue with this section's standalone omp instructions and default agent reasoning behavior. Do not require **poteto-mode**, install it automatically, or substitute a repository-relative docs path.

Read model-role labels from `<active-agent-dir>/pstack-models.md`, not `~/.agents/pstack-models.md`. Use the running omp session's active agent directory, honoring profiles and `PI_CODING_AGENT_DIR`; its default is `~/.omp/agent`. If the active directory cannot be established, treat setup as unavailable rather than guessing another profile's settings. Setup generates native agents under that directory's `agents/`. Select agents by name, never by passing a Cursor model slug or an invented `model` field. `auto` and `inherit-parent` seats have generated agents with no model field and follow omp's effective default routing.

For each independent fan-out, use **one** native `task` call with shared `context` and a `tasks` array. Each item contains a complete `task`, a `solutionSpace` describing the open design choices rather than the amount of work, an optional unique `name`, and an `agent` only when selecting an available native agent. Do not pass `subagent_type`, `readonly`, `run_in_background`, `environment`, `cloud_base_branch`, or an unsupported isolation or working-directory flag. Results auto-deliver; never poll. Use `wait` only when blocked on your own dispatched work.

Without setup or an available configured seat, omit `agent` to inherit the default available worker. State the actual routing and that vendor diversity is not guaranteed. A different seat name is not evidence of a different model or vendor. Analytical judges use `reviewer` or a full-capability general agent explicitly instructed not to edit; `scout` is only for research locating unknown files, not scoring candidates.

Open a todolist with one entry per phase (Frame, Fan out, Cross-judge, Pick, Graft, Verify) before launching anything.

## Phase A: Frame

Every candidate gets the same prompt, so the prompt is the contract.

In omp, choose the `arena runners` seats from the active-agent-directory role file and dispatch their corresponding generated agents as `pstack-arena-1`, `pstack-arena-2`, through `pstack-arena-N`. Keep at least two candidates, using the omitted-agent default when a seat is unavailable and naming that substitution. Do not invent additional agents or translate Cursor slugs into model selectors.

The runner-selection rule in step 3 below applies outside omp.

1. State the artifact each candidate is producing.
2. Derive the rubric, 3-6 concrete gradeable criteria for what success looks like on *this* task. It is the picker's tool in Phase D. Candidates only see the task.
3. Pick the runners from the `arena runners` line in the pstack settings file (`~/.cursor/rules/pstack-models.mdc` in Cursor, `~/.claude/rules/pstack-models.md` in Claude Code, `~/.agents/pstack-models.md` in other harnesses), by default `claude-fable-5-2-high`, `claude-opus-5-5-high-fast`, and `gemini-4-neon-xhigh`. An `auto` or `inherit-parent` entry is the parent model, so omit `model` and spawn a general-purpose subagent (`generalPurpose` in Cursor). If your subagent tool rejects a slug, use the nearest valid slug of the same family from its error message or your harness's model list, or drop the seat, keep at least two runners, and say so. Families go by prefix, and the longest match wins: `claude-fable-*`, `claude-*`, and `gemini-*`, after dropping a leading `cursor-`. Any other slug's family is its text before the first hyphen. Spawn more for multiple design directions, and repeat one model when the work is generation-bound, not judgment-sensitive. Pick each subagent's reasoning level per the Subagents section of the **poteto-mode** skill.
4. Give each candidate its own output location (a git worktree where possible, otherwise `/tmp/arena-<slug>/candidate-<n>/`), per the **separate-before-serializing-shared-state** principle skill.

In omp, the parent assigns disjoint writable output paths for independent artifacts or creates a separate worktree for each code candidate that would otherwise edit the same source paths. Put each candidate's exact working directory and permitted paths in its brief, and instruct it to work there rather than in the parent's checkout. A path in the brief is not a `task` working-directory or isolation flag.

## Phase B: Fan out

In omp, dispatch all N candidates in **one** `task` call using `context` and `tasks[]`, selecting the available `pstack-arena-N` agent on each item or omitting `agent` for a default-worker substitution. Each item's `task` includes the grounding path, its exact working directory and output path, the artifact contract, and a short rationale naming alternatives considered and rejected. Include `solutionSpace` on every item.

Outside omp, spawn all N subagents in one message with `run_in_background: true`, each with the task, the path to the shared grounding, its own output path, and instructions to produce the artifact and a short rationale naming the alternatives it considered and what it rejected.

If a candidate produces no output, proceed with N-1 and note the dropout.

## Phase C: Cross-judge

In omp, after all candidates complete, choose from the `arena cross-judge pool` via its corresponding native agents `pstack-cross-judge-1` through `pstack-cross-judge-N`. Before choosing, verify both the parent's model vendor and the judge's effective model vendor from routing evidence; agent names and aggregator provider names do not establish vendor independence. Use only a judge verified to be from another vendor. If setup or a seat is unavailable, an omitted-agent default worker or `reviewer` is eligible only when its effective vendor is verified to differ. Otherwise skip the cross-vendor judge and explicitly report it unavailable, including when the parent's vendor is unknown. Never call an unverified judge cross-vendor.

Dispatch that judge with a one-item `tasks` batch, shared `context`, and a complete `task` plus `solutionSpace`. A generated cross-judge is a full-capability general agent: instruct it not to edit, to read every candidate, score each by path label on every rubric criterion, and recommend a base. A verified eligible `reviewer` can do the same. Do not use `scout` for this judgment. While it judges, proceed with your own Phase D reading.

Confirm the delivered judge's resolved routing before treating its verdict as cross-vendor. If it fell back to the parent's vendor or the result does not establish its vendor, report the cross-vendor judgment unavailable; do not count that verdict as independent confirmation.

The cross-judge selection rule below applies outside omp.

After all Phase B candidates complete, spawn one readonly judge from the `arena cross-judge pool` line in the pstack settings file (`~/.cursor/rules/pstack-models.mdc` in Cursor, `~/.claude/rules/pstack-models.md` in Claude Code, `~/.agents/pstack-models.md` in other harnesses), by default `claude-opus-5-5-high-fast`, `gemini-4-neon-xhigh`. The judge is never from the parent's vendor, and Fable counts as Claude for that check, so use the first entry from another vendor. An `auto` or `inherit-parent` entry is the parent model. If you do not know the parent's model, use the first real slug and say that the vendor check did not run. If your subagent tool rejects a slug, use the nearest valid slug of the same family from its error message or your harness's model list, then the next such entry, or skip the judge, and say so. While you read in Phase D, the judge scores each candidate, by path label, on each rubric criterion and recommends a base.

## Phase D: Pick a base

Read every candidate end to end before picking. Score each against the rubric criterion by criterion, not on holistic feel, and compare with the cross-judge when Phase C ran one. Agreement on the base confirms the pick. Disagreement means one of you is biased or the rubric was ambiguous. Read both rationales before deciding.

Pick the base a future maintainer can extend most easily without breaking invariants. When two feel tied, prefer the cleaner boundary or smaller API, per the Laziness Protocol.

## Phase E: Graft

Walk each losing candidate once more for what is worth porting into the base, usually one or two things per candidate, not most of it. Fold each graft in by hand, per the **redesign-from-first-principles** principle skill, so the result stays coherent under one mental model. Don't paste mechanically.

If the candidates converge on one shape, that is strong agreement. Note it and ship the consensus shape. No graft is needed. If they wildly diverge, Phase A was under-specified. Reframe and re-run rather than averaging the divergence.

## Phase F: Verify

Verify the synthesized artifact like any other output, per the **prove-it-works** principle skill. If verification finds a problem the arena missed, either Phase A was wrong (re-frame and re-run) or a candidate caught it and you missed the graft (go back to Phase E). Don't paper over it.

## Outputs

One synthesized artifact, with a short synthesis note alongside naming the base and why, the cross-judge's verdict or that Phase C skipped the judge, each graft with its source candidate, what was rejected and why, any convergence or dropouts, and the verification result.
