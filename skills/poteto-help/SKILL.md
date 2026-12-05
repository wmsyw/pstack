---
name: poteto-help
description: Guides users through pstack setup, /poteto-mode, and picking the skill, playbook, or principle for a task. Type /poteto-help with a question.
disable-model-invocation: true
---

# Poteto help

## Harness first

In OMP, read `skill://poteto-mode/references/omp.md` before the rest of this map. It governs every routed skill and playbook, including model selection, task dispatch, history, and project skill paths. Read other skills with `skill://<name>` and bundled assets with `skill://<name>/<path>`; do not depend on `../../docs` being copied by a standalone skill installer. If a guide page is not installed, read its public mirror copy at `https://github.com/backnotprop/pstack/blob/main/<path>` instead.

OMP user prompts use `/skill:<name>`: `/skill:setup-pstack`, `/skill:poteto-mode`, and `/skill:poteto-help`. Translate every suggested pstack command below to that native form; neither Cursor's unprefixed commands nor Claude Code's `pstack:` prefix apply. Custom Modes, their Option+Enter/Alt+Enter UI, and Cursor's `/loop` are not OMP features.

Check `<active-agent-dir>/pstack-models.md` and `<active-agent-dir>/agents/` for OMP model setup. The active agent directory defaults to `~/.omp/agent`, changes for named profiles (normally `~/.omp/profiles/<name>/agent`), and can be relocated by `PI_CODING_AGENT_DIR`. A missing `~/.agents/pstack-models.md` is not evidence that OMP setup is missing. Native project skills live in `.omp/skills/<name>/SKILL.md`; user skills live in `<active-agent-dir>/skills/`.

OMP setup records plain role labels and generates native agents: `pstack-code` for feature/refactoring, `pstack-bug-fix`, `pstack-perf`, `pstack-hillclimb`, `pstack-judgment` for judgment/prose, `pstack-swarm`, plus panel lists `pstack-arena-1..N`, `pstack-cross-judge-1..N`, and `pstack-interrogate-1..N`. Exact selectors come from `omp models ls --json`, not Cursor slugs. `auto` and `inherit-parent` produce agents with no `model` field. Setup does not overwrite `config.yml` or change `task.perCallModel`; native files are rediscovered on the next dispatch, subject to operator policy.

Without OMP setup, omit `agent` for general workers and explain that they inherit configured routing, not a guaranteed Cursor default. Report actual routing and any absent vendor diversity in panels. For setup or cost questions, offer `/skill:setup-pstack` once, but do not claim every role runs on the defaults below. Use the [OMP installation reference](https://github.com/backnotprop/pstack/blob/main/docs/harness/omp.md) for native package details.

Answer the user's question about pstack, hand them a prompt they can send, and link the file the answer came from. For a help question, don't start the work. The user asked how, and a pstack run spends real tokens, so let them send the prompt.

A message that asks for work, such as "use pstack to fix this bug", is not a help question. Read [`poteto-mode`](../poteto-mode/SKILL.md) (OMP: `skill://poteto-mode`) and do the work under it. In Cursor, mention once that a Custom Mode keeps it on; in OMP, use the adapter instead of Custom Mode advice.

This file maps questions to the skills and guide pages that hold the answers. Those files own the details. Read the file you route to before you quote it, and trust it when it disagrees with this map, subject to the harness adapter. The links here point into the installed plugin, which the user may not be able to open, so give the user the file's public copy: `https://github.com/cursor/plugins/blob/main/pstack/` followed by its path for upstream Cursor content, or `https://github.com/backnotprop/pstack/blob/main/` for this mirror's OMP content.

## Find out what they need

Infer the need from the message and the conversation. A named situation, such as "which skill reviews a PR?", goes straight to its section. If the need is still unclear, ask one multiple-choice question with these options, then answer only the section they pick:

- Get set up
- Start a task with `/poteto-mode`
- Pick a skill for a situation
- Fix a run that went wrong
- Make pstack my own

Check the state that changes the answer, and mention it only when it does:

- In Cursor, no `~/.cursor/rules/pstack-models.mdc`, or in Claude Code, no `~/.claude/rules/pstack-models.md`, means setup hasn't recorded choices there and roles use that harness's defaults. Other harnesses use `~/.agents/pstack-models.md` except OMP: check the active native file and apply the setup-free routing described above.
- No `verify-*` skill or other app harness in the project means agents have no scripted way to drive the app. Mention `/create-verification-skill` when the question is about proving a change works.
- No formal verification skill in the project means no property is checked past what tests reach. Mention `/create-formal-verification-skill` when the question is about a race, an invariant, or another case tests rarely hit. When one exists and the code it covers changed after the commit it records as last in sync, mention `/maintain-formal-verification-skill` if the question touches that code.

When the model settings file is missing and it matters, ask whether the user wants to pick a model for each role and a reasoning budget now. It matters when the user is new, the question is about setup or cost, or the answer depends on which models run. Ask at most once per chat. If the need is also unclear, ask both questions together. Offer two choices:

- Now: give them `/setup-pstack` (OMP: `/skill:setup-pstack`) to type, and answer their question too.
- Later: answer their question, and add one line saying roles keep their harness defaults, or in OMP inherit configured routing with no guaranteed vendor diversity, until they run setup.

## Get set up

1. In OMP, clone `https://github.com/backnotprop/pstack.git` and run `omp plugin link /absolute/path/to/pstack` with the clone's absolute path, or install a managed copy with `omp plugin install github:backnotprop/pstack`. No `sudo` or user config overwrite is needed; linking records native plugin state and requires keeping the clone in place. In Cursor, install with `/add-plugin pstack` in chat, or from Customize in the sidebar. In other harnesses, run `npx skills add backnotprop/pstack` and pick the skills.
2. Run [`/setup-pstack`](../setup-pstack/SKILL.md) (OMP: `/skill:setup-pstack`). It asks for a reasoning budget and maps models to roles. Cursor and Claude Code write a rule for new chats; OMP writes plain role labels and native agents in the active agent directory, discovered on the next dispatch. Then it offers once each to generate a verification skill and a formal verification skill for the project, unless the project already has one. OMP writes project skills under `.omp/skills/`.
3. Start a real task with `/poteto-mode` (OMP: `/skill:poteto-mode`), a goal, and a check that can pass or fail.

Skills do not start work merely because the package is installed. OMP honors `disable-model-invocation: true`: marked skills stay available through `/skill:<name>` and `skill://<name>` without appearing in the model's automatic skill catalog. The [README](../../README.md) and [guide page 1](../../docs/guide/01-setup.md) have the details; in a standalone OMP skill installation, use their public mirror copies if those files are absent. Offer to word their first prompt with them, per [`references/prompting.md`](references/prompting.md).

If cost is the worry, say where the tokens go and how to spend fewer. pstack spends extra tokens on subagents and review panels. Rerun `/setup-pstack` (OMP: `/skill:setup-pstack`) and pick a smaller supported budget or cheaper available models. A role set to `auto` or `inherit-parent` uses inherited routing; in OMP it omits the generated agent's `model` field, preserving operator routing rather than guaranteeing the parent's exact model. A shorter panel list runs fewer subagents, one for each entry. Save `/poteto-mode` (OMP: `/skill:poteto-mode`) for work that needs rigor.

pstack is built for Cursor, and it also installs in Claude Code with `/plugin marketplace add cursor/plugins`, then `/plugin install pstack@cursor-plugins`. There, each command takes a `pstack:` prefix, such as `/pstack:poteto-mode`. The [Claude Code adapter](../../docs/harness/claude-code.md) maps the Cursor names, and a step that needs a Cursor-only feature, such as Bugbot or Automations, is skipped with a one-line note.

This mirror's skills also work in other harnesses (Claude Code, Codex, Pi, OpenCode, and others) through `npx skills add backnotprop/pstack`. OMP has the native plugin install above and the bundled `skill://poteto-mode/references/omp.md` adapter; install the full native package so routed skills can read it. The Harness section of [`poteto-mode`](../poteto-mode/SKILL.md) maps the other harnesses' subagent, question, transcript, and settings paths. Custom Modes and `/loop` are Cursor features.

## Start a task with `/poteto-mode`

`/poteto-mode` matches the task to a playbook, copies the playbook's steps into the todo list, and runs the other skills as the steps need them. A good prompt states the goal and how to tell it's done. It doesn't list skills, because a hand-written sequence tends to drop or reorder steps the playbook would keep. Read [`references/prompting.md`](references/prompting.md) before you help word one. [Guide page 2](../../docs/guide/02-poteto-mode.md) has examples.

In Cursor, whether `/poteto-mode` stays on depends on how the user starts it:

- Enter on `/poteto-mode` attaches the skill to one message. It fades as the chat moves on.
- Option+Enter on Mac or Alt+Enter on Windows, or Use as Mode from the skill entry, makes it a Custom Mode. It stays in context every turn until the user exits the mode, and it stays out of casual turns.
- Cursor's docs list Custom Modes in the Agents Window and the CLI. In OMP, invoke `/skill:poteto-mode` for each new task and use normal follow-ups within that task; do not recommend Cursor's UI or keybindings.

Link [Cursor's skills docs](https://cursor.com/docs/skills) for Cursor questions and the [OMP adapter](https://github.com/backnotprop/pstack/blob/main/docs/harness/omp.md) for OMP questions. Mid-chat, "new task" makes the mode match a fresh playbook. In Cursor, `/poteto-mode` uses `poteto-agent` for its playbook subagents, and a user-created subagent can use `subagent_type: "poteto-agent"`. OMP instead selects the generated role agent with native `task` items, or omits `agent` for a setup-free general worker. Never recommend Cursor's `subagent_type`, `model`, or `run_in_background` task fields in OMP.

## Pick a skill

The default answer is `/poteto-mode`, which runs most of the others when its steps need them. Name a skill directly when the user wants more or less of something than the playbook gives. Read the skill before you recommend it, and give one example prompt.

| The user wants to | Skill |
|---|---|
| Do any non-trivial task with rigor | [`/poteto-mode`](../poteto-mode/SKILL.md) |
| Check that the agent understood their goal and the problem before it starts | [`/in-your-own-words`](../in-your-own-words/SKILL.md) |
| Get a prompt rewritten deeper, not bigger, before sending it: what a top professional would add, their raw material and methods, and an outside check. It returns the prompt and doesn't do the task | [`/sharpen`](../sharpen/SKILL.md) |
| Learn the expert words for what they're building, including words borrowed from neighboring fields, with every cited source checked, and get their description rewritten with them | [`/reframe`](../reframe/SKILL.md) |
| Know how code works now, or where new code should live | [`/how`](../how/SKILL.md) |
| Know why code is shaped this way, or where a number came from | [`/why`](../why/SKILL.md) |
| Understand a change or subsystem, explained plainly | [`/teach`](../teach/SKILL.md) |
| Catch up on their own recent work on a topic | [`/recall`](../recall/SKILL.md) |
| Catch up on what changed in this chat since their last message, in plain words and small visuals, with every item waiting on them listed and decidable from the reply alone | [`/ketchup`](../ketchup/SKILL.md) |
| Catch up like `/ketchup`, in a short subtitled video of slides, with the waiting calls as text under it | [`/ketchup-video`](../ketchup-video/SKILL.md) |
| Know what a small diff could break outside itself | [`/blast-radius`](../blast-radius/SKILL.md) |
| Settle types and module shape before code that crosses a function boundary | [`/architect`](../architect/SKILL.md) |
| Get several attempts at one brief, merged into the best one | [`/arena`](../arena/SKILL.md) |
| Run parallel checks over slices, or race workers, using the harness's supported isolation | [`/swarm`](../swarm/SKILL.md) |
| Have different models review a diff and try to break it | [`/interrogate`](../interrogate/SKILL.md) |
| Fix a bug test-first when a cheap local test exists | [`/tdd`](../tdd/SKILL.md) |
| Apply TypeScript rules to `.ts` or `.tsx` work | [`/typescript-best-practices`](../typescript-best-practices/SKILL.md) |
| Strip comments before review, using a reviewer that didn't write them | [`/no-comments`](../no-comments/SKILL.md) |
| Clean AI tells out of prose | [`/unslop`](../unslop/SKILL.md) |
| Write docs, an RFC, a README, a PR description, or a commit message to a standard | [`/technical-writing`](../technical-writing/SKILL.md) |
| Hear the last reply again in plain words | [`/bro`](../bro/SKILL.md) |
| Give agents a scripted way to drive the app and prove behavior | [`/create-verification-skill`](../create-verification-skill/SKILL.md) |
| Bring a verification skill and its feature map back in line with the app | [`/maintain-verification-skill`](../maintain-verification-skill/SKILL.md) |
| Formally verify a race, invariant, or other property that tests rarely reach | [`/create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) |
| Bring a formal verification back in line after the code it covers changed, and learn whether a failure is drift or a bug | [`/maintain-formal-verification-skill`](../maintain-formal-verification-skill/SKILL.md) |
| Show a TLA+ model or a Lean 4 proof as Mermaid charts, with the shortest path to each rule break or unproven gap | [`/statechart`](../statechart/SKILL.md) |
| Vet a performance number before reporting or acting on it | [`/benchmark-checklist`](../benchmark-checklist/SKILL.md) |
| Run a large or cross-cutting change, or one to review after stepping away | [`/figure-it-out`](../figure-it-out/SKILL.md) |
| Keep a decision log during a run, and review it afterward | [`/show-me-your-work`](../show-me-your-work/SKILL.md) |
| Pick a model for each role and a reasoning budget | [`/setup-pstack`](../setup-pstack/SKILL.md) |
| Turn their own working habits into a personal mode skill | [`/automate-me`](../automate-me/SKILL.md) |
| Turn what a finished task taught into skill edits | [`/reflect`](../reflect/SKILL.md) |
| Stop agents from repeating the same mistakes in this repo | [`/correct`](../correct/SKILL.md) |
| Audit agent-facing prose, replace enforceable rules with code and checks, and prune the rest by blinded ablation | [`/no-prose`](../no-prose/SKILL.md) |
| Build a page whose buttons wake a Grok Bot over a webhook | [`/make-bot-ui`](../make-bot-ui/SKILL.md) |
| Find their way around pstack | `/poteto-help` |

If a skill directory next to this one is missing from the table, read its frontmatter and route by its description. The `principle-*` directories are covered under principles below.

Close calls:

- `/how` explains what the code does. `/why` explains the reasons. `/teach` runs one or both and explains the result plainly.
- `/arena` gives every worker the same brief and merges the best parts. `/swarm` splits work into slices or a race and returns one report.
- `/interrogate` reviews the diff. `/blast-radius` looks for breakage outside the diff and proves the one fact that makes the change safe.
- `/recall` rebuilds context across recent chats. `/ketchup` covers only this chat since the user's last message. Resuming one specific chat or branch is the Session pickup playbook.
- `/figure-it-out` designs one rigorous run. The Autonomous run playbook drives one task to a finish condition.
- `/correct` starts from recurring agent mistakes and encodes fixes. `/no-prose` audits existing docs, rules, and skills top-down and deletes prose that fails blinded ablation.

Not in pstack:

- `/deslop`, `control-cli`, and `control-ui` ship in the `cursor-team-kit` plugin.
- `/loop` and `/create-skill` are Cursor built-ins.
- pstack has no `/orchestrate` skill. If the slash menu shows `/orchestrate`, another plugin provides it.

## Playbooks and principles

Playbooks are step lists inside `/poteto-mode`, not skills, so they have no slash command. Inside `/poteto-mode`, describing the task picks one, and these phrases name one directly:

- "babysit this pr" or "check on pr 123" runs Babysit. It drives the PR to merge-ready and stops there. It doesn't merge unless the user asks to merge, land, or ship.
- "land the stack" runs Shipping.
- "take over this branch" runs Session pickup.
- "pause safely" runs Pause safely.
- "full autopilot on this queue" runs Autopilot-full. "autopilot, don't merge" runs Autopilot-stack.
- "run the eval playbook" runs Eval.

Without `/poteto-mode`, a phrase such as "babysit this pr" can start Cursor's own skill for the same job instead. The Playbooks section of [`poteto-mode`](../poteto-mode/SKILL.md) lists every playbook. [Guide page 6](../../docs/guide/06-verify-and-ship.md) covers opening, babysitting, and landing a PR.

pstack has no planning skill. Cursor's Plan Mode works alongside it. For work that spans phases or stacked PRs, asking `/poteto-mode` for a plan runs the [Multi-phase plan playbook](../poteto-mode/playbooks/multi-phase-plan.md), which writes the plan and doesn't implement it. For a design question, the Prototype playbook or `/architect` settles it in code first.

Principles are one-rule skills that `/poteto-mode` reads and cites in its replies. The user rarely invokes one. They steer with the names instead, as in "apply prove it works. show me the real output." Typing `/principle-<name>` still loads one on demand. [Guide page 8](../../docs/guide/08-principles.md) lists them.

## Fix a run that went wrong

| Symptom | Fix |
|---|---|
| The mode stopped applying after a few turns | In Cursor, start it as a Custom Mode, or start each task with `/poteto-mode`. In OMP, invoke `/skill:poteto-mode` for each new task; Custom Mode UI does not apply. |
| A question got treated as the next step of the last task | Say "new task", or say the turn doesn't need the mode. |
| A new model choice had no effect | Cursor and Claude Code rules apply to new chats. In OMP, check the active native role-label file and generated agent, then operator overrides; agents are rediscovered on the next dispatch. |
| Runs cost more than expected | See the cost paragraph under Get set up. |
| A skill didn't load on its own | Marked skills require explicit invocation or a routed skill read. In OMP, use `/skill:<name>` or `skill://<name>` and check native discovery; do not change approval or invocation policy to force loading. |
| Parallel agents overwrote each other | Give each writer a disjoint slice or its own worktree. Cursor cloud agents can provide separate machines; OMP's native tasks do not imply that isolation. |
| An overnight run moved but finished nothing | In Cursor, `/loop` needs a check that can pass or fail, not a duration. OMP uses the adapted Autonomous run playbook, not Cursor's `/loop`. See [guide page 7](../../docs/guide/07-overnight.md), applying the harness adapter. |
| The reply claims success from a green build | Ask for the real command, flow, stored value, or profile. That's the prove-it-works principle. |

For a run that drifts, [`references/prompting.md`](references/prompting.md) has one-line steers. [Guide page 10](../../docs/guide/10-recipes-and-pitfalls.md) has more pitfalls and the recipes worth copying.

## Make pstack my own

- [`/automate-me`](../automate-me/SKILL.md) drafts a personal mode skill from the user's own history, to use alongside `/poteto-mode`.
- [`/reflect`](../reflect/SKILL.md) after a session turns its lessons into skill edits the user approves.
- `/poteto-mode write a skill for <workflow>` runs the authoring playbook. The eval playbook tests a skill change blind.
- Fix a misbehaving skill in its own PR, not inside the feature work where it went wrong.

[Guide page 9](../../docs/guide/09-make-it-yours.md) covers each of these.

## Reply

Lead with the answer. Give at most one example prompt in a code block, adapted from [`references/recipes.md`](references/recipes.md) when one fits, then the link to that file. Keep it short unless the user asked for the whole map.
