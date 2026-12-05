# Syncing this mirror

This repo mirrors [`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack) and adds its own edits: the top mirror section of `README.md`, harness-neutral skill rewrites, and native OMP packaging and adapters.

Two branches keep those edits safe:

- `upstream` holds Cursor's files exactly, with no local edits.
- `main` is `upstream` plus this mirror's edits.

Never copy Cursor's files onto `main` directly. That erases the edits.

## Steps

1. Copy Cursor's latest `pstack/` folder onto the `upstream` branch:

   ```bash
   git clone --depth 1 --filter=blob:none --sparse https://github.com/cursor/plugins.git /tmp/cursor-plugins
   git -C /tmp/cursor-plugins sparse-checkout set pstack
   git switch upstream
   rsync -a --delete --exclude .git --exclude MIRROR.md /tmp/cursor-plugins/pstack/ ./
   git add -A
   git commit -m "upstream: cursor/plugins/pstack @ $(git -C /tmp/cursor-plugins rev-parse --short HEAD)"
   ```

2. Merge it into `main`. Git applies only what changed upstream and keeps the mirror's edits:

   ```bash
   git switch main
   git merge upstream
   ```

   A conflict means Cursor changed a line this mirror also changed. Keep Cursor's new meaning and reapply the harness-neutral wording.

   Also keep the community fixes listed under "What this mirror changes" in `README.md`, unless Cursor has shipped the same fix. Then take Cursor's version and drop the fix from that list.

   Preserve the native OMP assets on `main`: root `package.json`, the adapted root `plugin.json`, `docs/harness/omp.md`, `skills/poteto-mode/references/omp.md`, and `mirror-assets/omp-check.mjs`, along with OMP branches in skills and the setup guide. Do not replace the root package with Cursor's plugin manifest or discard its native `omp` metadata and package-file selection. The bundled `skills/poteto-mode/references/omp.md` is the canonical runtime adapter; `docs/harness/omp.md` is the repository installation reference. Keep both usable without making standalone skills depend on `../../docs` being installed.

   The root `plugin.json` omits only upstream's Agent Plugins `$schema` marker so OMP uses conventional native discovery. Keep its other metadata and the separate `.cursor-plugin` assets. Do not restore that marker blindly: the strict validator rejects `disable-model-invocation: true` and other existing skill fields. Keep that frontmatter on explicit-only skills; removing it to satisfy a validator changes invocation behavior. After a manifest change, check actual OMP skill discovery in an isolated agent/plugin environment, not only static assets. No marketplace registration or staging copy is required for the native link/Git path.

   Keep every mirror-specific README addition above `<!-- mirror:end -->`; everything below that boundary stays the upstream README. Reapply OMP mappings to newly changed upstream instructions without removing Cursor, Claude Code, or other harness behavior.

   Carry only bug fixes. A PR that changes what a skill tells the agent, like a new style rule, belongs upstream at cursor/plugins. Decline it here.

3. Refresh the bundled Comment Sicko prompt, then check that no new Cursor-only instructions arrived:

   ```bash
   cp agents/comment-sicko.md skills/no-comments/references/comment-sicko.md
   git diff upstream@{1} upstream -- skills | grep -nE '\.cursor/|agent-transcripts|cursor-team-kit|create-skill|Task'
   ```

   Rewrite any new hits the same way as the existing edits. The Harness section in `skills/poteto-mode/SKILL.md` lists the other mappings; `skills/poteto-mode/references/omp.md` governs OMP routing before generic skill and playbook instructions. Retain native `/skill:<name>` invocation, `.omp/skills`, active-agent-dir role files, configured setup-free routing, and existing approval boundaries rather than importing Cursor task fields or model slugs.

   Then give Codex the explicit-only mark. Codex ignores `disable-model-invocation: true` and reads `agents/openai.yaml` instead, so this script writes that file for each marked skill and removes the ones it wrote for skills that lost the mark:

   ```bash
   python3 mirror-assets/codex-policy.py
   ```

   Run the small native asset check after resolving the merge and preserving the OMP files:

   ```bash
   node mirror-assets/omp-check.mjs
   ```

   `npm run check:omp` runs the same check from the native root package. It checks repository assets; it does not install the plugin or overwrite user configuration.

4. Add a row to the top of `SYNC-LOG.md` with the date, the upstream version, and the result. Add one also when nothing changed upstream.

5. Push both branches:

   ```bash
   git push origin main upstream
   ```
