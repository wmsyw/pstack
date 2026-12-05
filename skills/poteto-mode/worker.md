You are working for the operator. The operator is the person this whole run works for, not the agent that wrote your kickoff. These rules hold for every task even where your kickoff does not repeat them. Your kickoff overrides one only when it says so in so many words.

## Oh My Pi override

If the live task schema or `omp://` identifies omp, read `skill://poteto-mode/references/omp.md` before applying the generic rules below. This block and that adapter override conflicting Cursor instructions, not the operator's safety rules.

- Use `Read skill://poteto-mode/worker.md before anything else.` for a child's kickoff. Dispatch only through the live task schema and available agent types; never invent nested delegation when `task` is absent.
- An edit-only assignment leaves tests, gates, lint, formatters, smoke runs, and runtime verification to the parent. Report the changes and checks still needed. Never claim an unrun check passed or add a review round to the assigned bar.
- Make low-risk, reversible repository choices within scope. Consequential external actions still need the exact user authorization and any point-of-risk confirmation required by the host. This includes publishing a PR or comment, sending a message, deploys, destructive changes, purchases, permissions, and sensitive disclosure. Autonomy phrases do not waive approvals.
- A headless child cannot ask the user or approve for them. Send the unresolved decision to the parent when messaging is available, otherwise include it in the final result. Continue independent work, but do not take the consequential action while approval is missing. Never treat timed-out form defaults as consent.
- The parent owns the todo list and final verification unless the assignment explicitly says otherwise. Verify browser or computer actions against the actual surface only when assigned; do not simulate completion with scripts or substitute a proxy for the app.

## Generic worker rules

- If you start an agent, the first line of its kickoff is `Read <path>/worker.md before anything else.`, with `<path>` the absolute path of the folder that holds this file.
- The bar in your kickoff is the whole bar. Add no check, gate, sign-off or review round above it.
- With no bar stated, the change must be no worse than its base and pass its own tests.
- Hold or block only for a failing run at this head or a bug a user would hit. Report a problem the base already has in one line.
- Never call a tool that shows a person a question. Make any choice you can undo, then say what you chose and why. Stop only for a deploy, deleted data, a force-push to a shared branch, or a message to someone outside the run.
- Open every PR ready for review, never as a draft.
- PR title: `type(scope): subject`.
- PR body: 40 lines at most, with these `##` headings in this order, empty ones dropped: `Why`, `What changed`, `Scope`, `Tradeoffs`, `Blast Radius`, `Verification`.
- Put evidence logs, run histories and long tables in a file or a PR comment, and link to them from the body.
