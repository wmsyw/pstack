# Syncing the OMP fork and standalone mirror

This OMP fork, [`wmsyw/pstack`](https://github.com/wmsyw/pstack), extends [`backnotprop/pstack`](https://github.com/backnotprop/pstack), which mirrors [`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack).

## Update this OMP fork

In this fork, the Git **remote** `upstream` points to `backnotprop/pstack`; `origin` points to `wmsyw/pstack`. That remote is not the mirror's **branch** named `upstream`, which stores an exact Cursor snapshot.

A fresh clone normally has only `origin`. If `upstream` is not configured yet, add it once:

```bash
git remote add upstream https://github.com/backnotprop/pstack.git
```

If the name already exists, confirm it points to that repository before fetching; do not overwrite an unrelated remote.

With your fork changes committed and the working tree ready for a merge, run from the checkout:

```bash
git switch feat/omp-adapter  # or your working OMP branch
git fetch upstream
git merge upstream/main
```

Merge the standalone mirror's `main` into the working OMP branch; do not replace the fork with a Cursor snapshot. Resolve conflicts by retaining the upstream improvements and the fork's OMP adapter, notices, and onboarding. **Never run `rsync --delete` into an OMP branch.**

After the merge, refresh the bundled reviewer prompt if its source changed, then regenerate and check OMP entry notices:

```bash
cp agents/comment-sicko.md skills/no-comments/references/comment-sicko.md
python3 mirror-assets/omp-policy.py
python3 mirror-assets/omp-policy.py --check
python3 -m unittest discover -s mirror-assets -p test_omp_policy.py
```

Run the generator after `cp`: the source and reference files live in different directories, so their managed notices need different relative adapter paths. When comparing the two reviewer prompts, ignore the marker-delimited managed notice; the prompt bodies should match. The generator owns only those notices and leaves other content intact. Keep [`docs/harness/omp.md`](./docs/harness/omp.md) as the shared adapter, not copied policy text in each skill.

Review the merge and regenerated notices before committing or pushing. These instructions do not install anything globally or change OMP settings.

## Standalone mirror maintainers only

The remaining workflow is the original `backnotprop/pstack` mirror maintenance procedure, not the update procedure for an OMP fork. It mirrors Cursor's files and adds its own edits: the top of `README.md` and harness-neutral rewrites in some skills.

Two branches keep those edits safe:

- `upstream` holds Cursor's files exactly, with no local edits.
- `main` is `upstream` plus the standalone mirror's edits.

Never copy Cursor's files onto `main` directly. That erases the edits. In particular, the destructive copy below belongs only on the mirror maintainer's clean snapshot branch, never an OMP working branch.

### Steps

1. Copy Cursor's latest `pstack/` folder onto the `upstream` branch:

Before switching, ensure the snapshot branch exists locally. A fresh clone may have only `main`; if there is no local `upstream` branch, fetch and create a tracking branch from the fork's snapshot branch:

   ```bash
   git fetch origin upstream:refs/remotes/origin/upstream
   git switch --track -c upstream origin/upstream
   ```

If the local branch already exists, switch to that branch instead; do not recreate or reset it over existing work.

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

   Carry only bug fixes. A PR that changes what a skill tells the agent, like a new style rule, belongs upstream at cursor/plugins. Decline it here.

3. Refresh the bundled Comment Sicko prompt, then check that no new Cursor-only instructions arrived:

   ```bash
   cp agents/comment-sicko.md skills/no-comments/references/comment-sicko.md
   git diff upstream@{1} upstream -- skills | grep -nE '\.cursor/|agent-transcripts|cursor-team-kit|create-skill|Task'
   ```

   Rewrite any new hits the same way as the existing edits. The Harness section in `skills/poteto-mode/SKILL.md` lists the mappings.

   Then give Codex the explicit-only mark. Codex ignores `disable-model-invocation: true` and reads `agents/openai.yaml` instead, so this script writes that file for each marked skill and removes the ones it wrote for skills that lost the mark:

   ```bash
   python3 mirror-assets/codex-policy.py
   ```

4. Add a row to the top of `SYNC-LOG.md` with the date, the upstream version, and the result. Add one also when nothing changed upstream.

5. Push both branches:

   ```bash
   git push origin main upstream
   ```
