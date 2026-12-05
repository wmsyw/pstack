---
name: no-prose
description: "Audit unstructured agent-facing prose, replace enforceable rules with code, types, lints, and tests, and prune remaining text by blinded ablation. Use for /no-prose, or /skill:no-prose in omp."
disable-model-invocation: true
---

# No prose

Audit unstructured agent-facing text in scope, replace enforceable rules with executable code, types, lints, or tests, and keep only prose that proves its value under blinded ablation.

In Oh My Pi (omp), invoke `/skill:no-prose`. If **poteto-mode** is installed, first read `skill://poteto-mode/references/omp.md`; that adapter governs OMP routing and evaluation before the generic instructions below. Otherwise use this skill's standalone guidance. Invoke installed named skills with `/skill:<name>` or read them programmatically through `skill://<name>`; if a referenced principle skill is absent, apply the enforcement steps below directly.

Scope defaults to the repository root, or to the directories and files the caller names.

## 1. Inventory and classify

List every unstructured agent-facing file in scope, including `AGENTS.md`, `CLAUDE.md`, your harness's rules and skills folders (`.cursor/rules/**` and `.cursor/skills/**` in Cursor, `.claude/rules/**` and `.claude/skills/**` in Claude Code, `.agents/skills/**` in Codex, OpenCode, and others; `.omp/skills/**`, `.omp/rules/**`, `.omp/AGENTS.md`, and the sticky `.omp/RULES.md` in OMP), and architecture or spec docs. For multi-file audits, record each file's byte size and total bytes before and after edits. Classify each individual claim, not just whole files, into restates code or types, mechanically enforceable, or irreducible judgment call.

OMP's native user equivalents are `<active-agent-dir>/skills/**`, `<active-agent-dir>/rules/**`, `<active-agent-dir>/AGENTS.md`, and `<active-agent-dir>/RULES.md`. The active root defaults to `~/.omp/agent`, but `PI_CODING_AGENT_DIR` and named profiles can relocate it (profiles default to `~/.omp/profiles/<name>/agent`). Resolve the active root from the session's configuration context, not by scanning `~/.omp`. Include user-level files only when the caller explicitly puts them in scope; repository scope does not authorize changing global instructions or unrelated files. Do not scan private global session data.

## 2. Enforce first and delete dead prose

Apply the **principle-encode-lessons-in-structure** skill before ablating any prose.

1. Delete claims that restate code, types, package scripts, or rules an existing linter or compiler check already enforces.
2. Convert remaining mechanically enforceable claims in scope into types, typed APIs, lints whose error messages name the replacement, or tests. Verify each new check fails on a real violation, then delete the replaced prose completely. Never leave duplicate prose beside the check.
3. Never delete an operational, runtime, or security rule based on a speculative sketch for code you did not inspect or edit. Keep operational, risk, and policy guardrails until real enforcing code exists and passes verification.
4. Shrink always-on root files such as `AGENTS.md` and `CLAUDE.md` (and OMP's `.omp/AGENTS.md` and sticky `.omp/RULES.md` when in scope) to concise survivors that checks cannot catch. Keep task-specific judgment calls in on-demand skills or path-scoped rules instead of moving them into always-on root files.

If zero prose survives Step 2, or if you are reviewing a single short file whose only survivors are concise unencodable operational or policy guardrails, stop here and reply concisely without adding an ablation section or byte-count ceremony. When the caller only asked for an audit and pruned files across multiple docs, close with a brief next-step pointer to Step 3 for the surviving prose instead of padding the reply with an unrun plan.

## 3. Run a blinded ablation eval on surviving prose

When **poteto-mode** is installed, follow its [Eval playbook](../poteto-mode/playbooks/eval.md) for blinding and grading hygiene whenever surviving prose remains to justify. In OMP, read it through `skill://poteto-mode/playbooks/eval.md` and apply the OMP adapter's task and judge routing. Without it, use the self-contained protocol below.

For standalone OMP delegation, use batched `task`, even for one item: `{"context": "Shared audit scope and evaluation rubric.", "tasks": [{"task": "Complete the assigned evaluation arm or blinded grading pass with the supplied inputs.", "solutionSpace": "The evaluation protocol is fixed; task outcomes or grades are unknown."}]}`. Replace the example strings with the complete assignment and omit `agent` for the default worker. Use `scout` only for unknown-file exploration, not evaluation or grading. Do not pass `subagent_type`, `readonly`, or `model`. Results auto-deliver; never poll. Use `wait` only when blocked with nothing else to do. Run evaluation arms in separate approved checkouts; this task shape alone does not isolate files. For cross-vendor grading, select an existing allowed judge agent through the item's `agent` only when its configured route supplies the required vendor; otherwise use an independent default-worker grading pass and report that cross-vendor independence was not available.

1. Pick 1 or 2 representative real tasks from the repository, each with an objective rubric and automated stress or probe tests.
2. Pre-register the prune rule before running any arm. For example, drop the larger text set unless its median beats the smaller set by at least 2 points with no probe regressions.
3. Run 3 fresh isolated replicates per condition on clean commits that differ only in the text under test:
   - Condition A has the full current instructions and skills.
   - Condition B has domain-only instructions.
   - Condition C has minimal root instructions only, with zero skills and zero extra docs.
4. Audit every run's raw transcript for actual file opens and leaks. Distinguish files the agent actually opened from files merely sitting in the system prompt, and flag any cross-condition read of git history, sibling branches, or other runs.
5. Grade blinded diffs and built artifacts only. Strip branch names, commit SHAs, and agent notes before grading. Score with automated probe tests plus a separate judge model from another vendor, counterbalancing order for pairwise comparisons.

## 4. Report, prune by the rule, and encode failures

1. Report the scorecard across Conditions A, B, and C with medians, replicate spreads, probe pass rates, and byte sizes before and after.
2. List every doc and skill that was never opened, every leak or blinding defect found in transcripts or artifacts, and every case where extra text helped or hurt.
3. Delete every doc, rule, or skill that fails the pre-registered prune rule. Never rationalize keeping prose that missed the bar.
4. Convert every recurring failure mode seen across replicates into a test, type, or lint instead of adding new prose.
