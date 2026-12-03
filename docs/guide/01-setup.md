# Set up pstack

In this page you install pstack, optionally pick which models it uses, and run your first task. OMP uses this fork's full checkout; Cursor and Claude Code use their official plugins.

## Install this fork in OMP

Clone the whole repository so shared instructions and assets stay available:

```bash
git clone https://github.com/wmsyw/pstack.git
cd pstack
pwd
omp config path
```

`omp config path` reports the active agent **directory**, not a config filename. In that directory's existing `config.yml` (or `config.yaml` when used), enable skill commands and add the checkout's absolute `skills` path:

```yaml
skills:
  enableSkillCommands: true
  customDirectories:
    - /absolute/path/to/pstack/skills
```

Merge this fragment; do not replace your config or its existing `skills` settings. Preserve every existing `customDirectories` entry when adding the path: config overlays replace arrays, not append to them. The usual global config is `~/.omp/agent/config.yml` and the project config is `.omp/config.yml`; use the reported path because profiles can change it.

Start a new OMP session. Use `/skill:<name>` rather than the Cursor commands used later in this guide:

```text
/skill:how how does this command handle cancellation?
/skill:poteto-mode add a --json flag. text output stays byte-identical.
/skill:poteto-help which skill should I start with?
```

The [OMP adapter](../harness/omp.md) is loaded before the skill body and defines OMP tools, delegation, model routing, and precedence. The 58 manual-only skills stay opt-in instead of activating from matching descriptions. `/skill:setup-pstack` remains available, but setup is optional: you can start a task immediately.

Keep the full checkout, including the adapter, skills, playbooks, agent prompts, references, scripts, and supporting assets. Skills-only installers can omit the shared adapter and dependencies. No OMP extension/plugin package is needed, and cloning does not automatically install anything globally, edit OMP settings, or register agents.

`customDirectories` loads skills, not the bundled agent definitions. You do not need to register `poteto-agent` or `comment-sicko`: the adapter provides a generic `task` fallback. Exact pstack role routing works with `task.perCallModel` off: configure role-backed task agents or `task.agentModelOverrides` through `modelRoles`, then dispatch by agent name; do not pass a per-call `model`. Without a role-specific route, the generic `task` fallback follows the effective task-agent routing (override or agent model before parent/configured fallback), not necessarily the parent model. Cursor slugs and the model defaults below are not OMP model identifiers. A multi-agent panel does not imply distinct models.

The following plugin installation and model examples describe Cursor and Claude Code. In OMP, follow the adapter for setup, verification-skill locations, and session behavior.

## Install the official plugin (Cursor or Claude Code)

In a Cursor chat, run:

```text
/add-plugin pstack
```

Cursor confirms the plugin is installed.

In Claude Code, run `/plugin marketplace add cursor/plugins`, then `/plugin install pstack@cursor-plugins`. This installs the official generated Claude Code tree, not `wmsyw/pstack` or its OMP adapter. Claude Code prefixes plugin commands, so each command in this guide takes a `pstack:` prefix there, such as `/pstack:setup-pstack`, which writes its model rule to `~/.claude/rules/pstack-models.md`. The [Claude Code adapter](../harness/claude-code.md) covers the other differences.

## Pick your models

Run:

```text
/setup-pstack
```

[`/setup-pstack`](../../skills/setup-pstack/SKILL.md) detects the models you have access to, asks for a reasoning budget, shows you each role (code delegates, judgment, the review panels), and asks what you want. Answer the questions. It writes `~/.cursor/rules/pstack-models.mdc`, a small rule every pstack skill reads.

The defaults are the same as the `large` budget. Code, prose, and judgment run on Opus 5.5 at `xhigh` reasoning, and the review panels and swarm workers run at `high`. No role runs above `xhigh`. Outside a review panel, Fable 5.2 runs only when you name it for a task or after two Opus 5.5 runs of the same brief fail their check. `medium` lowers each role one level and `small` lowers it two, and both spend fewer tokens.

You only override what you care about. A role with no line in the rule keeps the skill's default. To restore a default, delete that role's line. A rerun of `/setup-pstack` keeps any role whose model differs from the default. When a default changes, a rule written before the change still pins the old default until you run `/setup-pstack` again. That run replaces the old defaults it recognizes, tells you which, and keeps your other choices. To drop a pin it does not recognize, delete that role's line or the file first.

To make a role intentionally use the parent model, choose `inherit-parent` or `auto` and ensure the selected generic task agent has no overriding route; omitting the task item's `model` alone does not bypass configured agent routing. Both values mean the same thing, and neither is a model slug. For a panel role the value is a list, and one subagent runs per entry, so the list length sets the panel size. Setup also configures `swarm workers`, the default model for every `/swarm` worker unless a race names a model for each arm.

## Accept the verification offers, or don't

At the end of setup, `/setup-pstack` looks for a way to prove app behavior in your project, either a `verify-*` skill or an existing harness. If it finds neither, it offers once to generate one with [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md).

Say yes and it writes `.cursor/skills/verify-<app>/`, a project-local skill that teaches agents to drive your app the way a user does. It proves the skill works once before handing it over. Say no and setup moves on. You can run `/create-verification-skill` yourself any time. [Verify and ship](./06-verify-and-ship.md#create-a-project-verification-skill) covers it in depth.

If you're new to pstack, say yes. An agent that can check its own work keeps going until the check passes. An agent that can't hands every result back to you to check by hand. Of everything in this guide, the verification skill pays off the most.

Then setup offers once to generate a formal verification skill with [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md), unless the project already has one. Tests check the cases someone thought to write. A formal verification skill checks one key property of your code, such as "a job never runs twice at once", in every case within a stated scope. Say yes when your code has concurrency, retries, a state machine, or a parser, where a bug is costly and tests rarely reach the case that breaks. Otherwise say no, and run it later if that changes. [Verify and ship](./06-verify-and-ship.md#prove-a-property-with-a-formal-verification-skill) covers it.

After setup, start a new chat. The model rule applies to new sessions.

## Keep the cost in check

pstack spends extra tokens on subagents and review panels. That's the price of the rigor. To spend fewer:

- Rerun `/setup-pstack` and pick a smaller reasoning budget or cheaper models. A strong model in the main chat with cheaper, faster models in the code roles is a good split.
- Set a role to `auto` or `inherit-parent` so it runs on the chat's own model.
- Shorten a panel list. Each entry runs one subagent.
- Save `/poteto-mode` for work that needs rigor. A small, obvious edit doesn't.

## Run your first task

Pick something real but small, and describe it the way you'd describe it to a colleague:

```text
/poteto-mode add a --json flag to this command. text output stays byte-identical. verify both.
```

Watch the todo list. Its first items are the matched playbook's steps copied in, the Feature playbook for this prompt.

From here you can type normal follow-ups. To keep `/poteto-mode` on for the whole chat, pick it from the `/` menu with Option+Enter (Mac) or Alt+Enter (Windows) instead of Enter. That makes it a [Custom Mode](https://cursor.com/docs/skills#using-a-skill-as-a-custom-mode), which stays in context on every turn until you exit it. Custom Modes are available in the Agents Window and the CLI. Plain Enter attaches the skill to one message, and it fades as the chat moves on.

Next: [Route work through `/poteto-mode`](./02-poteto-mode.md).
