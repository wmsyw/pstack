# pstack in Oh My Pi (omp)

Install the full native package to discover its `skills/` and `agents/`. There are no npm dependencies, executable extension shims, or marketplace setup steps.

## Install

For a local checkout:

```sh
omp plugin link /absolute/path/to/pstack
```

The link follows the checkout, so later pulls and local edits are available without reinstalling. Restart omp to refresh the skill catalog after changes; task-agent definitions are rediscovered on dispatch.

For a Git install of this standalone mirror:

```sh
omp plugin install github:backnotprop/pstack
```

Append `#<ref>` to pin a branch, tag, or commit. Git installs require Git on `PATH`; omp supplies its own package-manager runtime. To refresh an unpinned Git install, use `omp plugin upgrade pstack`. Local links have nothing to upgrade.

These commands register a user-scoped plugin; they are not project-local installs. Use the same `--profile <name>` for installation and your sessions when using a named profile. User plugin storage normally lives under `~/.omp/plugins`, but profiles and initialized XDG roots can change it. Installation does not write model settings or project instructions.

## Use

Start omp in your project, then invoke:

```text
/skill:setup-pstack
/skill:poteto-mode <your task and acceptance criteria>
```

Setup is optional. It asks for model choices before writing `pstack-models.md` and generated native agents under the active agent directory (normally `~/.omp/agent`, or the profile/agent-directory override). It does not rewrite `config.yml`. Without setup, work uses the effective default worker route; no particular model or vendor diversity is promised. Only run setup when you authorize those personal files.

Most pstack skills carry `disable-model-invocation: true`. OMP loads them but hides them from the model's automatic skill catalog; `/skill:<name>` and `read` of `skill://<name>` still work when skills and skill commands are enabled. `setup-pstack` remains visible. Existing project/user skills can override same-named package skills.

The [canonical OMP adapter](../../skills/poteto-mode/references/omp.md) governs every routed skill and playbook before generic Cursor instructions. Inside omp, read it with `skill://poteto-mode/references/omp.md`; read other bundled assets through their owning `skill://<name>/<path>` URI.

## Compatibility and limits

The native `package.json` uses `omp: {}` and conventional skill/agent directories. Root `plugin.json` retains its metadata but deliberately omits the strict Agent Plugins `$schema` marker: that validator rejects pstack's hidden-skill flag and Cursor-only metadata such as `icon`, `color`, and `paths`. The permissive native provider preserves those flags; `.cursor-plugin` remains unchanged.

This is not Cursor Custom Modes, `/loop`, cloud agents, Automations, or Bugbot. The adapter maps supported workflows to the live OMP tools and reports unavailable integrations instead of inventing them. Tool availability, approvals, spawn/depth limits, configured agent overrides, and model credentials still apply. Disabling `omp-plugins` or ambient extension discovery can hide the installed package. A skills-only installer does not install the package's root agents; standalone skills use their documented fallback routes.

## Uninstall

```sh
omp plugin uninstall pstack
```

This removes the plugin registration/link, not the checkout. Optional setup files are separate: remove only the `pstack-models.md` and `pstack-*` agent files that setup created in the active agent directory if you also want to undo model routing. Do not remove unrelated user agents or configuration.

## Repository check

```sh
npm run check:omp
# Equivalent: node mirror-assets/omp-check.mjs
```

The dependency-free checker validates native package metadata, the skill/agent catalog, preserved hidden flags, and bundled asset/link targets. It does not install plugins, contact models, or verify runtime discovery.
