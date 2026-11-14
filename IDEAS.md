# Ideas for this repo

A backlog of ways to make this repo more useful, roughly ordered by effort.

## Quick wins

- [ ] **Pin this repo on your GitHub profile** and link it from your profile README (`UsmanQT/UsmanQT`). Recruiters and maintainers see it in one click.
- [ ] **Add a "lessons" line to every entry** (as #11048 and #11049 have). Lessons from review feedback show growth better than merged counts do.
- [ ] **Add GitHub topics** to the repo: `open-source`, `portfolio`, `cloud-custodian`, `pulumi`, `aws`.

## Automation

- [ ] **Auto-discover new PRs.** Extend `scripts/update_status.py` to run `search/issues?q=author:UsmanQT+type:pr+-user:UsmanQT` and append untracked PRs to `contributions.json` with a `needs-writeup` flag, so the Action can open an issue reminding you to write the What/Why entry.
- [ ] **Sync your nightly contribution task with this repo.** Your scheduled `nightly-oss-contribution` task already logs to `oss-contribution-log.md`. Have it append to `contributions.json` too, so new PRs show up here automatically.
- [ ] **Time-to-merge and review-round metrics.** The API gives `created_at`, `merged_at` and review counts. Show median time-to-merge per project. It shows which maintainers respond quickly, which helps you choose where to spend effort.
- [ ] **Lines changed and tests added per PR,** pulled from the API into the scoreboard (`+88 / −4 · 4 tests`).

## Make it a site

- [ ] **GitHub Pages site** generated from `contributions.json` and a Jinja template: filter by project, language and kind (fix/feature), with a contribution timeline chart.
- [ ] **One page per PR** (`/contributions/cloud-custodian-11315.md`) with the full story: issue → investigation → design options → review feedback → final diff. These make good blog posts and interview talking points.
- [ ] **Architecture diagrams** (Mermaid renders natively on GitHub) for the bigger fixes, such as the Pulumi provider lifetime sequence before and after `context.WithoutCancel`.

## Bigger ideas built on what you've learned

- [ ] **A "c7n policy pack" repo** using the filters you shipped: EKS extended-support cost alerts (`version-support`), DynamoDB PITR compliance (`recovery-period`), CloudTrail tagging. It shows the features in real use, not just their implementation.
- [ ] **A write-up: "Mixins for guarding unmodifiable cloud resources"** on the pattern behind #11050 and #11187 (including the MRO pitfall the tests caught). It's a good technical blog post.
- [ ] **A contributor-tooling CLI**: given an issue URL, check for existing open *and merged* PRs that reference it (the lesson from #11048), check whether it has the `help wanted`/`accepted` labels, and summarise the contributing rules and AI policy. You've done this by hand for OpenTofu, Pulumi and Hyperswitch.
- [ ] **Track "beyond code" contributions as data** (reviews, bug reports, triage) alongside PRs, since your Hyperswitch work shows that kind of contribution is real and should be visible.
