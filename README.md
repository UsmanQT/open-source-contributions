<div align="center">

# Open Source Contributions

**Usman Qureshi** · [@UsmanQT](https://github.com/UsmanQT)

Cloud governance · Infrastructure as code · Developer tooling

![Merged](https://img.shields.io/badge/merged-9-8250df?style=for-the-badge)
![In review](https://img.shields.io/badge/in%20review-11-1f883d?style=for-the-badge)
![Projects](https://img.shields.io/badge/projects-10-0969da?style=for-the-badge)
![Focus](https://img.shields.io/badge/focus-AWS%20%C2%B7%20Go%20%C2%B7%20Python%20%C2%B7%20TS-f78166?style=for-the-badge)

</div>

This repo collects my open-source work in one place. Each entry covers **what** I changed, **why** I built it that way (the design decision, alternatives I rejected, and what reviewers said), and **how I proved it worked**.

> **How I work:** I fix one issue per PR, write a test that fails before the change and passes after, run the project's full test suite, and say plainly what I did *not* test (for example, "not run against a live AWS account"). I use AI tools for investigation and drafting where a project's policy allows it. I review every line myself and can explain it, and I follow projects that ban AI-written code (such as OpenTofu).

---

## Contents

- [Scoreboard](#scoreboard)
- [Cloud Custodian](#-cloud-custodian): policy-as-code engine for cloud governance
- [Pulumi](#-pulumi): infrastructure as code in real languages
- [VS Code language services](#-vs-code-language-services): the CSS, JSON and HTML intelligence behind VS Code
- [Moby (Docker Engine)](#-moby-docker-engine): the open-source core of Docker
- [OpenCost](#-opencost): CNCF Kubernetes cost monitoring
- [Checkov](#-checkov): static analysis for IaC
- [Prowler](#-prowler): cloud security posture checks
- [Beyond code: reviews, bug reports, design proposals](#-beyond-code)
- [Early collaborative projects](#-early-collaborative-projects)
- [Recurring patterns](#recurring-patterns)

---

## Scoreboard

A GitHub Action refreshes this table daily from the GitHub API (`scripts/update_status.py`).

<!-- STATUS:START -->
**22 pull requests** across **9 projects**: 9 merged · 11 in review · 1 draft · 1 closed

| Status | Project | Pull request | Opened |
|:--|:--|:--|:--|
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `cloud-custodian` | [#11050](https://github.com/cloud-custodian/cloud-custodian/pull/11050) aws - kms, route53 - exclude AWS-managed resources from actions | 2026-08-24 |
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `cloud-custodian` | [#11187](https://github.com/cloud-custodian/cloud-custodian/pull/11187) aws - cloudtrail - skip shadow trails in tag actions | 2026-10-06 |
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `cloud-custodian` | [#11186](https://github.com/cloud-custodian/cloud-custodian/pull/11186) aws - invoke-lambda - fix KeyError when a qualifier is specified | 2026-10-06 |
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `cloud-custodian` | [#11316](https://github.com/cloud-custodian/cloud-custodian/pull/11316) aws - dynamodb-table - add recovery-period to set-continuous-backup | 2026-11-06 |
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `cloud-custodian` | [#11315](https://github.com/cloud-custodian/cloud-custodian/pull/11315) aws - eks - add version-support filter | 2026-11-06 |
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `pulumi` | [#25711](https://github.com/pulumi/pulumi/pull/25711) Stop `pulumi install` reporting component providers as exited prematurely | 2026-11-14 |
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `vscode-css-languageservice` | [#546](https://github.com/microsoft/vscode-css-languageservice/pull/546) Keep sibling combinators when a nested selector references `&` *(landed via [#577](https://github.com/microsoft/vscode-css-languageservice/pull/577))* | 2026-11-14 |
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `vscode-json-languageservice` | [#389](https://github.com/microsoft/vscode-json-languageservice/pull/389) Show number source text in document symbol details | 2026-11-16 |
| ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square) | `moby` | [#54324](https://github.com/moby/moby/pull/54324) api: document PreviousSpec field of Service | 2026-11-30 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `cloud-custodian` | [#11049](https://github.com/cloud-custodian/cloud-custodian/pull/11049) aws - glacier - deprecate tagging on the retired vault tag API | 2026-08-24 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `checkov` | [#7719](https://github.com/bridgecrewio/checkov/pull/7719) Keep JSON output structure consistent when no reports are produced | 2026-10-04 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `checkov` | [#7718](https://github.com/bridgecrewio/checkov/pull/7718) Add missing GCP resources to the taggable list | 2026-10-04 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `cloud-custodian` | [#11340](https://github.com/cloud-custodian/cloud-custodian/pull/11340) tools/c7n-org - run - exit non-zero when a worker raises | 2026-11-14 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `moby` | [#54201](https://github.com/moby/moby/pull/54201) integration-cli: migrate exec resize tests to integration | 2026-11-14 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `vscode-html-languageservice` | [#270](https://github.com/microsoft/vscode-html-languageservice/pull/270) Decode character references in link targets | 2026-11-15 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `vscode-css-languageservice` | [#580](https://github.com/microsoft/vscode-css-languageservice/pull/580) Report hex colors of invalid length with hexColorLength | 2026-11-24 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `cloud-custodian` | [#11380](https://github.com/cloud-custodian/cloud-custodian/pull/11380) tools/c7n-org - add --not-regions to skip regions | 2026-11-25 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `opencost` | [#4236](https://github.com/opencost/opencost/pull/4236) Match EXPORT_CSV_LABELS_LIST names against sanitized label keys | 2026-11-25 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `opencost` | [#4246](https://github.com/opencost/opencost/pull/4246) Bump klauspost/compress to v1.18.7 (CVE-2026-63209) | 2026-11-30 |
| ![open](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square) | `vscode-css-languageservice` | [#593](https://github.com/microsoft/vscode-css-languageservice/pull/593) Stop missing-colon recovery at the end of the rule | 2026-12-05 |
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

### `c7n-org --not-regions` to skip unreachable regions · [#11380](https://github.com/cloud-custodian/cloud-custodian/pull/11380) · ![in review](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square)

**What:** Some regions are listed as available to an account but can't be reached (for example, a region that was shut down but still shows up for accounts that once used it). Every policy then times out against that region, which turns a quick org-wide run into a slow one. I added `--not-regions` to `c7n-org run`, `run-script` and `report`.

**Why it's built this way:**
- **It mirrors `--not-accounts`,** which already exists. Users get the same shape for both: repeated or comma-separated values, like `-r`.
- **The exclusion runs after regions are resolved** (from `-r`, the account's own `regions`, or the defaults), so it also works with `-r all`. That's the case where you need it most.
- **`resolve_regions()` gets an optional third argument,** so every existing caller is unaffected, and with nothing to skip it returns exactly what it did before.

**Proof:** 5 tests, including all three commands end to end. All 5 fail without the change. Full suite: 6,635 passed.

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

### `pulumi install` falsely reports providers as crashed · [#25711](https://github.com/pulumi/pulumi/pull/25711) · ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square)

**What:** Since v3.273.0, `pulumi install` printed *"exited prematurely… This is always a bug in the provider"* for every Node.js component provider, even though the command succeeded. Fixes [#25637](https://github.com/pulumi/pulumi/issues/25637).

**Root cause (a lifetime/ownership bug):** A recent change registered providers started by `RunPackage` with the host, so `host.Close()` now sends them `Cancel`. But each provider's plugin context came from the *caller's* `ctx`, which `pulumi install` cancels as soon as its dependency-graph walk finishes. For language-host plugins, that cancellation killed the process early. The later `Cancel` hit a reset connection, and the host reported a crash.

**Why `context.WithoutCancel`:** The host owns these providers' lifetime, so their context shouldn't inherit the caller's cancellation. This gives them the same lifetime that binary providers already had (their `exec.Command` was never tied to the context). It's a one-line fix that corrects *who owns shutdown*, rather than hiding the error message.

**Proof:** `TestRunPackageProviderOutlivesCallerContext` fails with `context canceled` before the fix and passes after. I pasted real test output into the PR, as Pulumi's template asks.

**Outcome:** Merged on 2026-12-01. A Pulumi engineer tested the PR locally and confirmed it fixed the issue, and maintainer @tgummerer approved it.

---

## 🎨 VS Code language services

Microsoft's [CSS](https://github.com/microsoft/vscode-css-languageservice), [JSON](https://github.com/microsoft/vscode-json-languageservice) and [HTML](https://github.com/microsoft/vscode-html-languageservice) language services power hover, outline, links and validation in VS Code (and in many other editors through LSP). They're TypeScript, and each fix closes an issue from the main `microsoft/vscode` tracker.

### Sibling combinators lost with `&` in nested selectors · [#546](https://github.com/microsoft/vscode-css-languageservice/pull/546) · ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square)

**What:** Hovering `.foo + .bar { .baz & {} }` rendered an HTML preview that split `.foo` and `.bar` into unrelated places. Fixes [microsoft/vscode#169900](https://github.com/microsoft/vscode/issues/169900).

**Why it's built this way:** I found two separate tree bugs, and both needed fixing:
1. `processSelector` moved only the *last* element out of the root on `&`. It now moves the whole parent context.
2. `cloneWithParent()` cloned only the ancestor chain and dropped *preceding siblings*. It now clones them too, under a new `RootElement` when needed.

I scoped the tests to check only the HTML preview, not specificity, so the PR wouldn't overlap with another open PR (#525).

**Outcome:** Maintainer @aeschli found that my PR and another contributor's (#545) each passed alone but produced a regression together: my `LabelElement.clone()` read the old `name` key, which #545 had moved. He merged both in [#577](https://github.com/microsoft/vscode-css-languageservice/pull/577), keeping both authors' commits and adding a one-line fix for the mismatch. **Lesson:** when two open PRs touch the same data structure, check how they combine, not just each on its own.

---

### Show the number as written in the JSON outline · [vscode-json-languageservice#389](https://github.com/microsoft/vscode-json-languageservice/pull/389) · ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square)

**What:** The outline showed `{ "id": 1457573422205218818 }` as `1457573422205218800`, because it parsed the number into a JavaScript double and printed it back. Fixes [microsoft/vscode#136645](https://github.com/microsoft/vscode/issues/136645).

**Why it's built this way:** An outline should show what's in the file, so number details now use the node's **source text** instead of a parse-then-print round trip. That fixes precision loss for every large integer, not just one case. I called out the visible side effect in the PR: `1.50` and `1e3` now show as written instead of as `1.5` and `1000`. When main moved on, I resolved the conflict with a merge commit rather than a force-push, so the reviewer's view of the history stayed intact.

---

### Report hex colors of invalid length · [#580](https://github.com/microsoft/vscode-css-languageservice/pull/580) · ![in review](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square)

**What:** The `hexColorLength` lint rule existed but never fired. `#12` was rejected by the parser before the linter saw it, so users got confusing errors (`at-rule or selector expected`) in CSS and SCSS, and no error at all in Less. Fixes [microsoft/vscode#81808](https://github.com/microsoft/vscode/issues/81808).

**Why it's built this way:** **Let the parser be lenient and the linter be strict.** The parser now accepts `#` followed by any number of hex digits, and the existing lint rule reports the bad lengths with a clear message. Before changing what counts as a `HexColorValue`, I checked every other consumer: color decorators already ignore invalid lengths, and completions only reuse the node text, so nothing downstream breaks.

---

### Stop missing-colon recovery at the end of the rule · [#593](https://github.com/microsoft/vscode-css-languageservice/pull/593) · ![in review](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square)

**What:** `a { color red }` correctly reported `colon expected`, but error recovery then skipped past the `}` and the next selector and consumed the colon in the *next* rule, producing false errors there. Fixes [microsoft/vscode#172233](https://github.com/microsoft/vscode/issues/172233).

**Why it's built this way:** Recovery should never cross a block boundary, so the default stop tokens are now `;` **and** `}`. Callers that pass their own stop tokens are unchanged, which keeps the fix small. Custom properties (`--x red }`) had no stop token at all, so I gave them the same one.

**Proof:** one test across the CSS, SCSS and Less parsers that expects exactly one error. 425 tests pass.

---

### Decode character references in HTML link targets · [vscode-html-languageservice#270](https://github.com/microsoft/vscode-html-languageservice/pull/270) · ![in review](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square)

**What:** `href="…?bar&amp;baz"` opened `…?bar&amp;baz` instead of `…?bar&baz`. Fixes [microsoft/vscode#116840](https://github.com/microsoft/vscode/issues/116840).

**Why it's built this way:** I matched what a browser does with the attribute value. A small decoder handles named references (from the existing entity table) and numeric references, and leaves anything it doesn't recognise unchanged, so a bare `&` can't be mangled. It runs only on the value used to build the target, after range handling, so the link's highlighted range in the editor doesn't move.

---

## 🐳 Moby (Docker Engine)

[moby/moby](https://github.com/moby/moby) is the open-source core of Docker, written in Go. Its AI policy allows AI-assisted PRs only on issues a maintainer has triaged, so I agree on the approach in the issue before coding and disclose AI use in the PR.

### Document `PreviousSpec` on `Service` in the API spec · [#54324](https://github.com/moby/moby/pull/54324) · ![merged](https://img.shields.io/badge/-merged-8250df?style=flat-square)

**What:** The Engine API returns `PreviousSpec` on a service after it's updated, and the Go type has the field, but the OpenAPI spec didn't document it. Clients generated from the spec, such as Rust's Bollard, silently dropped it. Fixes [#54284](https://github.com/moby/moby/issues/54284).

**Why it's built this way:**
- **The spec is the source of truth,** so I edited `api/openapi.yaml` and regenerated `swagger.yaml` with the project's own tooling. The generated diff is only the new property.
- **The versioned docs were backported in a separate commit** (API v1.25 to v1.57), because the field has existed since Docker 1.13. For v1.25–v1.27 I left out the sentence about the `rollback` parameter, since those versions don't document it.
- **Changed in review:** maintainer @thaJeztah asked for a direct `$ref` plus description instead of an `allOf` wrapper, since the tooling now supports it. I applied that across all 36 files.

**Outcome:** Approved by @thaJeztah and merged on 2026-12-08. It's documentation only; no daemon or Go type changes.

---

### Migrate exec-resize tests out of `integration-cli` · [#54201](https://github.com/moby/moby/pull/54201) · ![in review](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square)

**What:** Part of the long-running effort ([#50159](https://github.com/moby/moby/issues/50159)) to retire the old `integration-cli` suite. I removed `docker_api_exec_resize_test.go`.

**Why it's built this way:**
- **Delete what's already covered, migrate what isn't.** One test was a duplicate of existing "invalid size" subtests, so I removed it. The other is the regression test for a daemon panic, and nothing covered it, so I moved it to `integration/` and rewrote it with the typed API client instead of raw HTTP.
- **A stronger assertion:** the old test failed only on transport errors. The new one asserts that every resize succeeds, then pings the daemon to prove it didn't crash.
- **Fixed a hidden flaw:** the old test enabled the TTY only at start, which made resizing it questionable. The exec is now created with a TTY.

**Proof:** passed 20 of 20 repeated runs (`-test.count=20`) to rule out flakiness, and lint reports 0 issues.

---

## 💰 OpenCost

[opencost/opencost](https://github.com/opencost/opencost) is a CNCF project for measuring Kubernetes and cloud costs, written in Go.

### CSV export: match label names against sanitized keys · [#4236](https://github.com/opencost/opencost/pull/4236) · ![in review](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square)

**What:** Label keys come from Prometheus, which sanitizes them (`app.kubernetes.io/team` becomes `app_kubernetes_io_team`). The CSV exporter looked up names from `EXPORT_CSV_LABELS_LIST` exactly as configured, so any Kubernetes label containing `-`, `.` or `/` always produced an empty column. Relates to [#3587](https://github.com/opencost/opencost/issues/3587).

**Why it's built this way:**
- **Reused the project's existing helper** (`promutil.LookupWithSanitizedFallback`, added for GPU labels) instead of writing a second sanitizer that could drift.
- **An exact match still wins,** and column headers keep the names as configured, so existing setups that already used sanitized names behave the same.
- **Honest scope:** the reporter also saw an empty `Labels` column, which this doesn't fix. I wrote "Relates to", not "Fixes", and listed the two likely causes in the PR (old rows are never re-exported, or `kube_pod_labels` isn't reaching Prometheus).

---

### Bump `klauspost/compress` for CVE-2026-63209 · [#4246](https://github.com/opencost/opencost/pull/4246) · ![in review](https://img.shields.io/badge/-in%20review-1f883d?style=flat-square)

**What:** I bumped the dependency to v1.18.7 in all five Go modules that pin it. Fixes [#4192](https://github.com/opencost/opencost/issues/4192).

**Why it's built this way:** **The smallest possible diff:** each module changes only the version line and its two checksum lines, with no `go mod tidy` churn for reviewers to wade through. I included the two pricing modules because a maintainer had asked for them on a sibling dependency PR. The PR says plainly that OpenCost doesn't call the vulnerable function, so this clears scanner findings rather than an exploitable path.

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
| **prometheus/prometheus** · [#19730](https://github.com/prometheus/prometheus/issues/19730#issuecomment-7148551595) | Claimed a scrape-timeout bug with a written plan. When it turned out another contributor's earlier PR already covered it, and a third contributor had a follow-up ready, I stepped back publicly so they could continue. | Avoiding duplicate PRs saves maintainers review time. **Lesson:** a PR that says "Partially addresses" won't appear in a search for "Fixes", so read the PR list by hand before claiming an issue. |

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

1. **Don't break existing users.** No silent defaults (#11316), deprecate before removing (#11049), call out output-shape changes (#7719, json #389), and add optional arguments rather than changing signatures (#11380).
2. **Fix the class of bug, not just the instance.** Use mixins that guard every affected action (#11050, #11187), show source text instead of round-tripping every number (json #389), and stop error recovery at every block boundary (#593).
3. **Follow the codebase's precedent.** Reuse helpers, permissions and naming that already exist so the diff feels native (`--not-regions` mirrors `--not-accounts`; OpenCost #4236 reuses the existing label-lookup helper).
4. **Prove it.** Every PR has a test that fails before the change and passes after, and the description says what wasn't tested.
5. **Respect maintainer time.** One issue per PR, tight scope, ask about design before coding, never flood a single reviewer.

---

<div align="center">
<sub>Statuses update automatically · Entries are hand-written · Last curated December 2026</sub>
</div>
