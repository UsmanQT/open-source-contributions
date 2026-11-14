<div align="center">

# Open Source Contributions

**Usman Qureshi** · [@UsmanQT](https://github.com/UsmanQT)

Cloud governance · Infrastructure as code · Developer tooling

![Merged](https://img.shields.io/badge/merged-5-8250df?style=for-the-badge)
![In review](https://img.shields.io/badge/in%20review-6-1f883d?style=for-the-badge)
![Projects](https://img.shields.io/badge/projects-7-0969da?style=for-the-badge)
![Focus](https://img.shields.io/badge/focus-AWS%20%C2%B7%20Go%20%C2%B7%20Python%20%C2%B7%20TS-f78166?style=for-the-badge)

</div>

This repo collects my open-source work in one place. Each entry covers **what** I changed, **why** I built it that way (the design decision, alternatives I rejected, and what reviewers said), and **how I proved it worked**.

> **How I work:** I fix one issue per PR, write a test that fails before the change and passes after, run the project's full test suite, and say plainly what I did *not* test (for example, "not run against a live AWS account"). I use AI tools for investigation and drafting where a project's policy allows it. I review every line myself and can explain it, and I follow projects that ban AI-written code (such as OpenTofu).

---

## Contents

- [Scoreboard](#scoreboard)
- [Cloud Custodian](#-cloud-custodian): policy-as-code engine for cloud governance
- [Pulumi](#-pulumi): infrastructure as code in real languages
- [VS Code CSS Language Service](#-vs-code-css-language-service): CSS/SCSS/Less intelligence behind VS Code
- [Checkov](#-checkov): static analysis for IaC
- [Prowler](#-prowler): cloud security posture checks
- [Beyond code: reviews, bug reports, design proposals](#-beyond-code)
- [Early collaborative projects](#-early-collaborative-projects)
- [Recurring patterns](#recurring-patterns)

---

## Scoreboard

A GitHub Action refreshes this table daily from the GitHub API (`scripts/update_status.py`).

<!-- STATUS:START -->
**13 pull requests** across **5 projects**: 5 merged · 6 in review · 1 draft · 1 closed

| Status | Project | Pull request | Opened |
|:--|:--|:--|:--|
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `cloud-custodian` | [#11050](https://github.com/cloud-custodian/cloud-custodian/pull/11050) aws - kms, route53 - exclude AWS-managed resources from actions | 2026-08-24 |
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `cloud-custodian` | [#11187](https://github.com/cloud-custodian/cloud-custodian/pull/11187) aws - cloudtrail - skip shadow trails in tag actions | 2026-10-06 |
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `cloud-custodian` | [#11186](https://github.com/cloud-custodian/cloud-custodian/pull/11186) aws - invoke-lambda - fix KeyError when a qualifier is specified | 2026-10-06 |
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `cloud-custodian` | [#11316](https://github.com/cloud-custodian/cloud-custodian/pull/11316) aws - dynamodb-table - add recovery-period to set-continuous-backup | 2026-11-06 |
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `cloud-custodian` | [#11315](https://github.com/cloud-custodian/cloud-custodian/pull/11315) aws - eks - add version-support filter | 2026-11-06 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `cloud-custodian` | [#11049](https://github.com/cloud-custodian/cloud-custodian/pull/11049) aws - glacier - deprecate tagging on the retired vault tag API | 2026-08-24 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `checkov` | [#7719](https://github.com/bridgecrewio/checkov/pull/7719) Keep JSON output structure consistent when no reports are produced | 2026-10-04 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `checkov` | [#7718](https://github.com/bridgecrewio/checkov/pull/7718) Add missing GCP resources to the taggable list | 2026-10-04 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `cloud-custodian` | [#11340](https://github.com/cloud-custodian/cloud-custodian/pull/11340) tools/c7n-org - run - exit non-zero when a worker raises | 2026-11-14 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `pulumi` | [#25711](https://github.com/pulumi/pulumi/pull/25711) Stop `pulumi install` reporting component providers as exited prematurely | 2026-11-14 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `vscode-css-languageservice` | [#546](https://github.com/microsoft/vscode-css-languageservice/pull/546) Keep sibling combinators when a nested selector references `&` | 2026-11-14 |
| ![draft](https://img.shields.io/badge/-draft-6e7781?style=flat-square) | `prowler` | [#12683](https://github.com/prowler-cloud/prowler/pull/12683) Add cloudwatch_bedrock_runtime_alarms_configured check | 2026-09-01 |
| ![closed](https://img.shields.io/badge/-closed-cf222e?style=flat-square) | `cloud-custodian` | [#11048](https://github.com/cloud-custodian/cloud-custodian/pull/11048) aws - asg - fix tag action crash on value-spec tag values | 2026-08-24 |
<!-- STATUS:END -->

---

## ☁️ Cloud Custodian

[cloud-custodian/cloud-custodian](https://github.com/cloud-custodian/cloud-custodian) is a CNCF rules engine that lets teams write YAML policies to find and fix cloud resources (tag, stop, delete, notify). It's Python, with a large mocked-AWS test suite (6,500+ tests).

### EKS `version-support` filter · [#11315](https://github.com/cloud-custodian/cloud-custodian/pull/11315) · ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square)

**What:** I added a filter that annotates each EKS cluster with its Kubernetes version's support lifecycle (`versionStatus`, `endOfStandardSupportDate`, `endOfExtendedSupportDate`) from `DescribeClusterVersions`. Policies can then flag clusters on costly *extended support*, or clusters whose standard support ends within N days.

**Why it's built this way:**
- **Reused the existing API call and IAM permission** from the `upgrade-available` filter, so it adds no new permission to anyone's custodian role.
- **Built it as a value filter over an annotation** (`c7n:VersionSupport`) instead of a fixed "is-expiring" boolean. Users get the full value-filter vocabulary for free (`eq`, `in`, `value_type: expiration`, `op: lt`), and the annotation shows up in reports.
- **Unknown versions get an empty mapping, not an error,** so only `absent`/`empty` checks match them. One odd cluster can't break a whole policy run.
- I named it to sit next to `upgrade-available` and offered to rename it. Matching the project's existing naming makes a PR easier to accept.

**Proof:** 4 tests (recorded API data, status matching, expiration window under a frozen clock, unknown versions). All 4 fail without the change. Full suite: 6,392 passed.

---

### DynamoDB `recovery-period` for point-in-time recovery · [#11316](https://github.com/cloud-custodian/cloud-custodian/pull/11316) · ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square)

**What:** I added an optional `recovery-period` (1–35 days) to the `set-continuous-backup` action, mapped to `PointInTimeRecoverySpecification.RecoveryPeriodInDays`.

**Why it's built this way:**
- **No default value, on purpose.** The issue's sketch defaulted to 14 days. That would have silently cut retention from 35 to 14 days on every existing policy the next time it ran. Sending the field only when it's set keeps existing behaviour exactly the same.
- **The schema enforces the API's contract** (an integer from 1 to 35), so bad values fail at `custodian validate` time instead of at 3 a.m. against production.
- **An invalid combination is rejected explicitly:** `recovery-period` with `state: false` fails validation with a clear message instead of being silently ignored. I flagged this as negotiable in the PR.

**Proof:** 4 mock tests that assert the exact `update_continuous_backups` payload, including a regression guard showing the field is absent when unset. Full suite passes.

---

### CloudTrail: skip shadow trails in tag actions · [#11187](https://github.com/cloud-custodian/cloud-custodian/pull/11187) · ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square)

**What:** Multi-region and organization trails appear in *every* region's `DescribeTrails` output, but the tagging API rejects any ARN from another region. So `tag`, `remove-tag` and `mark-for-op` failed once per extra region, on every run. I made those actions skip shadow copies automatically.

**Why it's built this way:**
- **A mixin instead of a documentation fix.** "Remember to add an `is-shadow` filter" is a trap every user eventually falls into. A `SkipShadowTrail` mixin applies the same `IsShadow` exclusion that `update-trail`, `set-logging` and `delete` already use in that module, so the behaviour is now consistent across actions.
- **I followed existing precedent** (`SkipAwsManagedCatalog`, and my own KMS/Route 53 guards in #11050) so reviewers saw a familiar shape.
- **Kept the scope tight:** `rename-tag` and `auto-tag-user` weren't named in the issue, so I left them alone and offered to extend.

**Proof:** 4 tests against a mix of home-region, multi-region-shadow and org-shadow trails. Only the home trail's ARN reaches the API.

---

### KMS and Route 53: exclude AWS-managed resources from actions · [#11050](https://github.com/cloud-custodian/cloud-custodian/pull/11050) · ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square)

**What:** AWS-managed KMS keys (`alias/aws/s3`, …) and Route 53's auto-defined resolver rules are visible to customers, but customers can never modify them. Every mutating action against them failed on every run and produced pure error noise. I guarded 9 KMS actions and 6 resolver-rule actions.

**Why it's built this way:**
- **I guarded only mutating actions.** Filters and inventory still see these resources, because errors from *read* paths can mean real permission problems that shouldn't be hidden.
- **Skipped resources are logged as warnings,** so operators know why a resource wasn't touched.
- **An MRO trap caught by tests:** `set-rotation` and `schedule-deletion` already defined their own `process()`, which would have silently overridden the mixin. I split each into an unregistered `_Base` class plus a thin `Mixin, Base` subclass. The new tests caught the shadowing before review did.

**Proof:** 8 new tests (6 KMS, 2 Route 53). Each asserts that the managed resource is skipped and the customer-owned one is acted on.

---

### `invoke-lambda` KeyError with a qualifier · [#11186](https://github.com/cloud-custodian/cloud-custodian/pull/11186) · ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square)

**What:** The action checked `self.data.get('qualifier')` but then read `self.data['Qualifier']`, so any policy targeting a Lambda alias or version crashed. I fixed it to read the lowercase key the schema defines.

**Why:** It's the smallest correct fix, and the schema is the contract. I added a test that reproduces the issue's exact `KeyError`, plus a guard that no `Qualifier` is sent when none is configured.

---

### `c7n-org run` exits 0 when a worker crashes · [#11340](https://github.com/cloud-custodian/cloud-custodian/pull/11340) · ![in review](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square)

**What:** If a worker for an account or region died (for example, killed by the OOM killer), `c7n-org run` logged the error and still exited 0. CI pipelines reported success while whole accounts never ran.

**Why it's built this way:** I matched the sibling command `run-script`, which already sets `success = False` on the same branch. Other accounts still run and report as before; only the exit code changes. I credited the community member who found the root cause in the issue thread. The tests go through the real CLI (on a thread pool so patches reach the workers), because a unit test of the helper wouldn't catch the bug.

---

### Glacier: deprecate tagging on a retired AWS API · [#11049](https://github.com/cloud-custodian/cloud-custodian/pull/11049) · ![in review](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square)

**What:** AWS retired Glacier's vault tagging APIs. Custodian called `list_tags_for_vault` during *resource augmentation*, so even read-only Glacier policies crashed.

**Why it changed in review:** My first version removed the tag actions outright. Maintainer @ajkerrigan pointed out that this would break existing policies with confusing schema errors. I reworked it so the actions **stay registered as deprecated no-ops that log a warning**. The lesson: in a policy engine, the user's YAML is a public API, so you deprecate before you remove.

---

### ASG tag crash on value-spec tags · [#11048](https://github.com/cloud-custodian/cloud-custodian/pull/11048) · ![closed](https://img.shields.io/badge/-closed-cf222e?style=flat-square)

**What:** I routed ASG tag interpolation through the shared `resolve_tag_value` helper instead of a bare `str.format()`.

**Outcome:** Closed because the same bug had already been fixed in #10968. **Lesson:** search merged PRs, not just open ones, before starting. I now do this for every issue.

---

## 🏗 Pulumi

[pulumi/pulumi](https://github.com/pulumi/pulumi) is an infrastructure-as-code engine written in Go.

### `pulumi install` falsely reports providers as crashed · [#25711](https://github.com/pulumi/pulumi/pull/25711) · ![in review](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square)

**What:** Since v3.273.0, `pulumi install` printed *"exited prematurely… This is always a bug in the provider"* for every Node.js component provider, even though the command succeeded. Fixes [#25637](https://github.com/pulumi/pulumi/issues/25637).

**Root cause (a lifetime/ownership bug):** A recent change registered providers started by `RunPackage` with the host, so `host.Close()` now sends them `Cancel`. But each provider's plugin context came from the *caller's* `ctx`, which `pulumi install` cancels as soon as its dependency-graph walk finishes. For language-host plugins, that cancellation killed the process early. The later `Cancel` hit a reset connection, and the host reported a crash.

**Why `context.WithoutCancel`:** The host owns these providers' lifetime, so their context shouldn't inherit the caller's cancellation. This gives them the same lifetime that binary providers already had (their `exec.Command` was never tied to the context). It's a one-line fix that corrects *who owns shutdown*, rather than hiding the error message.

**Proof:** `TestRunPackageProviderOutlivesCallerContext` fails with `context canceled` before the fix and passes after. I pasted real test output into the PR, as Pulumi's template asks.

---

## 🎨 VS Code CSS Language Service

[microsoft/vscode-css-languageservice](https://github.com/microsoft/vscode-css-languageservice) powers CSS, SCSS and Less hover, completion and validation in VS Code. It's TypeScript.

### Sibling combinators lost with `&` in nested selectors · [#546](https://github.com/microsoft/vscode-css-languageservice/pull/546) · ![in review](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square)

**What:** Hovering `.foo + .bar { .baz & {} }` rendered an HTML preview that split `.foo` and `.bar` into unrelated places. Fixes [microsoft/vscode#169900](https://github.com/microsoft/vscode/issues/169900).

**Why it's built this way:** I found two separate tree bugs, and both needed fixing:
1. `processSelector` moved only the *last* element out of the root on `&`. It now moves the whole parent context.
2. `cloneWithParent()` cloned only the ancestor chain and dropped *preceding siblings*. It now clones them too, under a new `RootElement` when needed.

I scoped the tests to check only the HTML preview, not specificity, so the PR wouldn't overlap with another open PR (#525). That's a small courtesy that makes a single maintainer's review easier.

**Proof:** element-tree tests for `+`, `~`, mixed combinators and `&:hover`, in both SCSS and Less. 361/361 tests pass.

---

## 🔍 Checkov

[bridgecrewio/checkov](https://github.com/bridgecrewio/checkov) is a static analysis tool for Terraform, CloudFormation, Kubernetes and more.

| PR | What | Why |
|:--|:--|:--|
| [#7719](https://github.com/bridgecrewio/checkov/pull/7719) ![in review](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `--output json` printed only a summary object when there was nothing to scan. It now prints the standard `check_type / results / summary / url` structure. | **The output shape is a contract.** Tools that parse checkov JSON shouldn't need a special case for "empty". I called out the format change in the PR so maintainers could judge compatibility. |
| [#7718](https://github.com/bridgecrewio/checkov/pull/7718) ![in review](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | Added `google_sql_database_instance` (`user_labels`) and `google_container_cluster` (`resource_labels`) to the GCP taggable list. | These resources support labels under non-standard attribute names, so tagging checks silently skipped them. That's a false negative in a security tool. |

---

## 🛡 Prowler

[prowler-cloud/prowler](https://github.com/prowler-cloud/prowler) is an open-source cloud security posture tool.

### New check: `cloudwatch_bedrock_runtime_alarms_configured` · [#12683](https://github.com/prowler-cloud/prowler/pull/12683) · ![draft](https://img.shields.io/badge/-draft-6e7781?style=flat-square)

**What:** A new check that verifies a CloudWatch alarm watches the `AWS/Bedrock` namespace, to catch abuse, denial-of-wallet, throttling or content-filter spikes on GenAI workloads.

**Why it's built this way:**
- **Parses metric-math alarms too** (`Metrics[].MetricStat.Metric.Namespace`), not just the top-level namespace. Otherwise, well-built composite alarms would show as false FAILs. I added this as a new `namespaces` field so no existing check changes behaviour.
- **Region scoping is a judgment call, and I flagged it for review:** Bedrock metrics have no listable resource, so the check runs only in regions with *existing* Bedrock inventory (guardrails, agents, knowledge bases, invocation logging). That avoids spamming FAILs in regions nobody uses.
- **Returns MANUAL instead of FAIL** when alarms can't be listed, so it doesn't report a misconfiguration it can't confirm.

**Proof:** 8 check tests and 1 service test. All 361 CloudWatch and Bedrock tests pass, along with black, flake8, pylint, bandit and vulture.

---

## 🧭 Beyond code

Contributions that aren't merged code but still count: debugging, review and design discussion.

| Where | What I did | Why it mattered |
|:--|:--|:--|
| **juspay/hyperswitch** · [PR #13073 review](https://github.com/juspay/hyperswitch/pull/13073#pullrequestreview-5423878885) | Tested a Postgres 18 pinning PR end to end: compose configs, health checks, volume persistence, and all 536 migrations. | Reviews backed by real test runs are rare and useful to maintainers. |
| **juspay/hyperswitch** · issue #14615 | Found that `docker compose up` was broken on main: hunk #5 of `drop_id.patch` assumed rustfmt-formatted output, which the migration container doesn't produce. I confirmed the root cause with a PG17 control run and a rustfmt A/B test, then benchmarked two fixes (install rustfmt: 89 s / 261 MB, or skip `print-schema` in the container: 16 s / 7.8 MB) and recommended the second. | It's a regression that CI couldn't catch, because the CI runner has rustfmt. *(Juspay later disabled GitHub Issues, so the report is archived locally.)* |
| **juspay/hyperswitch** · #13563, #12285 | Triage: showed both issues were already fixed by merged PRs and pointed to the exact code. | It helps maintainers close stale issues. |
| **moby/moby** · [#31129](https://github.com/moby/moby/issues/31129#issuecomment-6869960139) | Diagnosed why `ContainerStatPath` returns a misleading "check API version" error: it's the only `HEAD` request, so there's no response body. I proposed a client-only fix that keeps `IsNotFound` semantics, and asked which option maintainers prefer before coding. | Agreeing on the design before writing the PR. |
| **microsoft/vscode** · [#191897](https://github.com/microsoft/vscode/issues/191897#issuecomment-6869807503) | Asked the maintainer a design question about `:has()` hover rendering before implementing it. | Same reason: settle the design before writing code. |

---

## 🎓 Early collaborative projects

Team projects from university, where I first learned PR-based collaboration.

| Project | My contributions |
|:--|:--|
| [ZachVeenstra/SmartJournal](https://github.com/ZachVeenstra/SmartJournal) · Swift / iOS | Firebase integration, account creation, profile editing and picture upload, journal feed with images ([6 merged PRs](https://github.com/ZachVeenstra/SmartJournal/pulls?q=author%3AUsmanQT)), plus reviews of teammates' PRs. |
| [MichiganDNR/OakWilt](https://github.com/MichiganDNR/OakWilt) · Vue + ML | Built for the Michigan DNR to detect oak wilt disease. I added client-side Firebase auth, environment-based API config (removing hardcoded `localhost`), and a model-retraining feedback loop. |
| [gvsucis/f24-bus-busted](https://github.com/gvsucis/f24-bus-busted) | Feature and UX improvements across the app. |

---

## Recurring patterns

Threads that run through most of these PRs:

1. **Don't break existing users.** No silent defaults (#11316), deprecate before removing (#11049), call out output-shape changes (#7719).
2. **Fix the class of bug, not just the instance.** Use mixins that guard every affected action (#11050, #11187), not one-off `if` statements.
3. **Follow the codebase's precedent.** Reuse helpers, permissions and naming that already exist so the diff feels native.
4. **Prove it.** Every PR has a test that fails before the change and passes after, and the description says what wasn't tested.
5. **Respect maintainer time.** One issue per PR, tight scope, ask about design before coding, never flood a single reviewer.

---

<div align="center">
<sub>Statuses update automatically · Entries are hand-written · Last curated November 2026</sub>
</div>
