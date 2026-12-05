# benny

benny gives you two cursor automations for slack issue reports. one triages each report. the other reproduces confirmed bugs and may prepare a small draft fix.

the files in this directory are dormant setup and automation sources. they do not appear as slash skills.

## omp boundary

this pack uses Cursor Automations, which this OMP adaptation does not support. installing pstack as an OMP plugin does not activate benny, schedule its jobs, or configure webhooks or Slack. the files here remain dormant setup and automation sources; do not move their skills into the OMP runtime skill catalog.

do not invoke Cursor automation endpoints or `update_state` from OMP, and do not claim that webhooks or Slack are configured. the Cursor setup below remains for Cursor.

running benny-style automation with OMP requires a separately selected external scheduler and integrations, plus explicit permission for their triggers, repository access, webhooks, and Slack actions. selecting, configuring, and authorizing those services is outside this adaptation; plugin installation supplies none of them.

## set it up

1. point cursor at [`FOR_AGENTS.md`](./FOR_AGENTS.md) and name the target repository.
2. let setup merge this whole directory into the target at `.cursor/automations/benny/`. it must preserve destination-only files and review conflicts instead of overwriting local edits.
3. let setup enable pstack in the target repository's `.cursor/settings.json` for shared dependencies:

```json
{
	"plugins": {
		"pstack": { "enabled": true }
	}
}
```

4. keep user-owned configuration outside the copied pack, for example in `.cursor/benny/`. adapt [`configuration.example.yaml`](./templates/configuration.example.yaml) and [`feature-map.example.md`](./skills/reproduce-and-fix-issues/references/feature-map.example.md).
5. commit `.cursor/settings.json`, `.cursor/automations/benny/`, and any secret-free configuration before enabling either automation.
6. review each new automation draft or update existing automations in their editors. then send a harmless test report and verify every source-channel post stays in the original thread.
