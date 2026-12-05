---
name: interrogate
description: "Use for \"interrogate\", \"adversarial review\", \"multi-model review\", \"challenge this\", \"stress test this code\", \"find blind spots\", or \"tear this apart\". Adversaries try to break a change or design, and only findings proven by a run survive."
disable-model-invocation: true
---

# Interrogate

## Oh My Pi (omp)

In omp, if **poteto-mode** is installed, first read `skill://poteto-mode/references/omp.md` and obey its canonical mappings instead of the generic harness instructions, Cursor fields, or model strings. If that optional adapter is unavailable, continue with this section's standalone omp instructions and default agent reasoning behavior. Do not require **poteto-mode**, install it automatically, or substitute a repository-relative docs path.

Read `interrogate reviewers` from `<active-agent-dir>/pstack-models.md`, not `~/.agents/pstack-models.md`, and select the corresponding generated native agents `pstack-interrogate-1` through `pstack-interrogate-N`. Use the running omp session's active agent directory, honoring profiles and `PI_CODING_AGENT_DIR`; its default is `~/.omp/agent`. If the active directory cannot be established, treat setup as unavailable rather than guessing another profile's settings. Generated `auto` and `inherit-parent` agents have no model field and follow omp's effective default routing. Never translate Cursor model slugs or pass a `model` field.

Without setup or an available configured seat, omit `agent` to inherit the default available worker. Report the actual routing and that model or vendor diversity is not guaranteed; different seat names do not prove independence. If a cross-vendor review is required, verify the effective vendors or explicitly report it unavailable rather than claiming independent vendors.

Dispatch all independent adversaries in **one** native `task` call with shared `context` and `tasks[]`. Each item has a complete `task`, `solutionSpace` describing the open failure modes rather than the amount of work, an optional unique `name`, and `agent` only when selecting an available native agent. Do not pass `subagent_type`, `readonly`, `run_in_background`, `environment`, or unsupported isolation or working-directory flags. Results auto-deliver; never poll. Use `wait` only when blocked on your own dispatched work.

Runtime adversaries use full-capability general native agents so they can run probes and keep repro-only changes in their own worktrees; forbid fixes and edits to the parent's checkout. Purely analytical review uses `reviewer` or a full-capability general agent explicitly instructed not to edit, never `scout`. `scout` is only for research locating unknown files. Analytical suspicions alone still do not meet this skill's run-proven finding contract.

Adversaries try to break a change or a design. A finding survives only when a run proves it. Report the findings. Do not apply fixes.

## Frame

The scope is what the user names. Otherwise it is the branch diff from its merge base with the base branch, through the working tree. State the intent with the **in-your-own-words** skill, from the user's message, the commits, and the PR description. Ask the user when the intent is unclear.

## Fan out

In omp, apply arena's framing and separation principles using this section's standalone mappings, supplemented by the canonical adapter when installed. Use `interrogate reviewers` and `pstack-interrogate-N` rather than arena seats. The parent creates each adversary's worktree and copies the scope's uncommitted changes into it before dispatch. Include the exact working directory, permitted repro paths, scope, and intent in every brief, and instruct the adversary to work there. Use the single native batch described above with `task` and `solutionSpace` on every item, not Cursor flags or model fields.

Outside omp, run Phase A steps 3 and 4 and Phase B of the **arena** skill, with four changes. Read the `interrogate reviewers` line in place of `arena runners`. Copy the scope's uncommitted changes into each worktree. Spawn each adversary as a general-purpose subagent (`generalPurpose` in Cursor).

In either harness, replace the arena task and rationale with the scope, the intent, and this brief:

> Break this change. Prove each finding with a run against the real code, such as a failing test, a repro script, or command output that shows the wrong behavior. For a design or plan, run a prototype or probe the current tree. Keep repros in your own worktree. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. Leave out anything you did not run. That covers style, naming, structure, and risks that need a future change to matter. No findings is a valid result.

## Verify

Verify each finding per arena Phase F by rerunning its command. Keep a finding when the output shows the failure and the failure breaks the intent. Drop the rest. Merge findings that share a root cause.

Skip arena Phases C, D, and E. Adversaries find different failures, so the verdict keeps every verified finding, not one adversary's list.

## Output

- **Intent**: the restatement.
- **Findings**: for each verified finding, the command, its output, how it breaks the intent, and the adversaries that found it. Say "no verified findings" when none survive.
- **Dropped**: for each adversary, the count of dropped findings and why.
