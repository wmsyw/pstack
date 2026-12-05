# Set up pstack

In this page you install the plugin, pick which models pstack uses, and run your first task. Setup is one command plus a short conversation.

## Install the plugin

### Oh My Pi (OMP)

From a local clone, run:

```bash
git clone https://github.com/backnotprop/pstack.git
omp plugin link /absolute/path/to/pstack
```

Use your clone's absolute path and keep the clone in place while linked. This registers the native package; it needs no `sudo` and does not overwrite your user configuration. For a managed Git installation instead, run `omp plugin install github:backnotprop/pstack`.

OMP commands use `/skill:<name>`, so the setup and mode commands are `/skill:setup-pstack` and `/skill:poteto-mode`. Programmatic reads use `skill://<name>`. Do not use Cursor's `/setup-pstack` or Claude Code's `/pstack:setup-pstack` prefix in OMP. The [OMP adapter](../harness/omp.md) maps the rest of this guide; its canonical runtime copy is `skill://poteto-mode/references/omp.md`, bundled in the `poteto-mode` skill and read before generic pstack instructions.

### Cursor and Claude Code

In a Cursor chat, run:

```text
/add-plugin pstack
```

Cursor confirms the plugin is installed.

In Claude Code, run `/plugin marketplace add cursor/plugins`, then `/plugin install pstack@cursor-plugins`. Claude Code prefixes plugin commands, so each command in this guide takes a `pstack:` prefix there, such as `/pstack:setup-pstack`, which writes its model rule to `~/.claude/rules/pstack-models.md`. The [Claude Code adapter](../harness/claude-code.md) covers the other differences.

## Pick your models

### OMP model routing

Run `/skill:setup-pstack`. It discovers real model selectors with `omp models ls --json`, asks which roles and supported reasoning levels you want, and records the choices in `<active-agent-dir>/pstack-models.md`. This is a plain role-label file, not a Cursor rule or an OMP `config.yml` replacement. Setup also generates native agent definitions under `<active-agent-dir>/agents/`:

| Role | Native agent |
|---|---|
| Feature and refactoring | `pstack-code` |
| Bug fix | `pstack-bug-fix` |
| Performance | `pstack-perf` |
| Hillclimb | `pstack-hillclimb` |
| Judgment and prose | `pstack-judgment` |
| Swarm workers | `pstack-swarm` |
| Arena runner list | `pstack-arena-1..N` |
| Arena cross-judge list | `pstack-cross-judge-1..N` |
| Interrogate reviewer list | `pstack-interrogate-1..N` |

`<active-agent-dir>` defaults to `~/.omp/agent`. Named profiles normally use `~/.omp/profiles/<name>/agent`; `PI_CODING_AGENT_DIR` can relocate it. Native user skills belong in its `skills/` directory, and native project skills in `.omp/skills/<name>/SKILL.md`. A missing `~/.agents/pstack-models.md` says nothing about OMP setup: check the active native directory instead.

OMP selectors are exact available `provider/id[:level]` values, not Cursor slugs. `auto` and `inherit-parent` both generate an agent with no `model` field, so OMP's configured routing decides its model. Operator overrides and approval policies still apply. Setup does not change `task.perCallModel` or write global settings; new native agent files are discovered on the next task dispatch.

You can skip setup. General workers then omit `agent` and inherit configured routing; Cursor's default models and reasoning budgets are not promises in OMP. Panels report their actual routing and any absent vendor diversity. To change a configured role or panel size, rerun `/skill:setup-pstack` rather than editing a Cursor rule.

### Cursor model rule

The unprefixed commands and model defaults in this subsection are Cursor instructions. Claude Code uses the `pstack:` prefix and its own rule path described above; OMP uses the branch above instead.

Run:

```text
/setup-pstack
```

[`/setup-pstack`](../../skills/setup-pstack/SKILL.md) detects the models you have access to, asks for a reasoning budget, shows you each role (code delegates, judgment, the review panels), and asks what you want. Answer the questions. It writes `~/.cursor/rules/pstack-models.mdc`, a small rule every pstack skill reads.

The defaults are the same as the `large` budget. Code, prose, and judgment run on Opus 5.5 at `xhigh` reasoning, and the review panels and swarm workers run at `high`. No role runs above `xhigh`. Outside a review panel, Fable 5.2 runs only when you name it for a task or after two Opus 5.5 runs of the same brief fail their check. `medium` lowers each role one level and `small` lowers it two, and both spend fewer tokens.

You only override what you care about. A role with no line in the rule keeps the skill's default. To restore a default, delete that role's line. A rerun of `/setup-pstack` keeps any role whose model differs from the default. When a default changes, a rule written before the change still pins the old default until you run `/setup-pstack` again. That run replaces the old defaults it recognizes, tells you which, and keeps your other choices. To drop a pin it does not recognize, delete that role's line or the file first.

You might be wondering what happens if you use Auto. Set a role to `inherit-parent` or `auto` and pstack omits the subagent `model` field, so the subagent inherits your parent chat model. Both values mean the same thing, and neither is a model slug. For a panel role the value is a list, and one subagent runs per entry, so the list length sets the panel size. Setup also configures `swarm workers`, the default model for every `/swarm` worker unless a race names a model for each arm.

## Accept the verification offers, or don't

At the end of setup, `/setup-pstack` (OMP: `/skill:setup-pstack`) looks for a way to prove app behavior in your project, either a `verify-*` skill or an existing harness. If it finds neither, it offers once to generate one with [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md) (OMP: `/skill:create-verification-skill`).

Say yes and it writes `.cursor/skills/verify-<app>/` in Cursor, or `.omp/skills/verify-<app>/` in OMP, a project-local skill that teaches agents to drive your app the way a user does. It proves the skill works once before handing it over. Say no and setup moves on. You can invoke the creation skill yourself any time. [Verify and ship](./06-verify-and-ship.md#create-a-project-verification-skill) covers it in depth; use the OMP adapter for native commands and paths.

If you're new to pstack, say yes. An agent that can check its own work keeps going until the check passes. An agent that can't hands every result back to you to check by hand. Of everything in this guide, the verification skill pays off the most.

Then setup offers once to generate a formal verification skill with [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) (OMP: `/skill:create-formal-verification-skill`), unless the project already has one. Tests check the cases someone thought to write. A formal verification skill checks one key property of your code, such as "a job never runs twice at once", in every case within a stated scope. Say yes when your code has concurrency, retries, a state machine, or a parser, where a bug is costly and tests rarely reach the case that breaks. Otherwise say no, and run it later if that changes. [Verify and ship](./06-verify-and-ship.md#prove-a-property-with-a-formal-verification-skill) covers it.

After setup in Cursor or Claude Code, start a new chat so its model rule applies. OMP reads the role-label file for routed work and rediscovers generated agents on the next dispatch; it does not require a Cursor Custom Mode or a new chat to discover those agent files.

## Keep the cost in check

pstack spends extra tokens on subagents and review panels. That's the price of the rigor. To spend fewer:

- Rerun `/setup-pstack` (OMP: `/skill:setup-pstack`) and pick a smaller supported reasoning budget or cheaper available models. A strong model in the main chat with cheaper, faster models in the code roles is a good split.
- Set a role to `auto` or `inherit-parent` so it uses inherited routing (in OMP, configured routing and operator overrides still apply).
- Shorten a panel list. Each entry runs one subagent.
- Save `/poteto-mode` (OMP: `/skill:poteto-mode`) for work that needs rigor. A small, obvious edit doesn't.

## Run your first task

Pick something real but small, and describe it the way you'd describe it to a colleague:

```text
/poteto-mode add a --json flag to this command. text output stays byte-identical. verify both.
```

In OMP, type the same task with the native skill command instead:

```text
/skill:poteto-mode add a --json flag to this command. text output stays byte-identical. verify both.
```

Watch the todo list. Its first items are the matched playbook's steps copied in, the Feature playbook for this prompt.

In Cursor, you can type normal follow-ups. To keep `/poteto-mode` on for the whole chat, pick it from the `/` menu with Option+Enter (Mac) or Alt+Enter (Windows) instead of Enter. That makes it a [Custom Mode](https://cursor.com/docs/skills#using-a-skill-as-a-custom-mode), which stays in context on every turn until you exit it. Custom Modes are available in Cursor's Agents Window and CLI. Plain Enter attaches the skill to one message, and it fades as the chat moves on. This UI and keybinding advice is Cursor-only: in OMP, invoke `/skill:poteto-mode` for each new task, and use normal follow-ups within the task.

Next: [Route work through `/poteto-mode`](./02-poteto-mode.md).
