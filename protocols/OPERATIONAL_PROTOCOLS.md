# DIF Operational Protocols — draft

These protocols implement approved governance without amending it. All operations are subject to project scope, risk and actual enforcement. No protocol grants new permissions.

## PR-01 — Task intake
Governance families: GOV-01, GOV-19.
Inputs: Approved scope, actor, revision, acceptance criteria.
Procedure: resolve current policy and authorized scope; validate inputs; execute only authorized steps; capture actual result and limitations.
Decision: Reject missing scope or approval; record task ID and risk.
Evidence: task ID, project ID, revision, actor, timestamp, inputs, result, reason, evidence references and reviewer where required.
Failure: stop protected action, preserve state, record reason and request authorized resolution. No silent bypass.

## PR-02 — Permission enforcement
Governance families: GOV-07, GOV-06.
Inputs: Actor, action, resource, destination, authorization.
Procedure: resolve current policy and authorized scope; validate inputs; execute only authorized steps; capture actual result and limitations.
Decision: Deny unauthorized or unknown protected operations before side effects.
Evidence: task ID, project ID, revision, actor, timestamp, inputs, result, reason, evidence references and reviewer where required.
Failure: stop protected action, preserve state, record reason and request authorized resolution. No silent bypass.

## PR-03 — Change and recovery
Governance families: GOV-06, GOV-18.
Inputs: Impact, diff, baseline, checkpoint when required.
Procedure: resolve current policy and authorized scope; validate inputs; execute only authorized steps; capture actual result and limitations.
Decision: Preserve unrelated changes; verify rollback and recovery.
Evidence: task ID, project ID, revision, actor, timestamp, inputs, result, reason, evidence references and reviewer where required.
Failure: stop protected action, preserve state, record reason and request authorized resolution. No silent bypass.

## PR-04 — Context and handoff
Governance families: GOV-05, GOV-10.
Inputs: Project ID, current revision, approved context.
Procedure: resolve current policy and authorized scope; validate inputs; execute only authorized steps; capture actual result and limitations.
Decision: Retrieve minimum authorized context; mark stale records; handoff pending work.
Evidence: task ID, project ID, revision, actor, timestamp, inputs, result, reason, evidence references and reviewer where required.
Failure: stop protected action, preserve state, record reason and request authorized resolution. No silent bypass.

## PR-05 — Engineering and tests
Governance families: GOV-02, GOV-08, GOV-09, GOV-14.
Inputs: Approved criteria, isolated environment, fixtures.
Procedure: resolve current policy and authorized scope; validate inputs; execute only authorized steps; capture actual result and limitations.
Decision: Execute relevant positive, negative and regression checks; record actual results.
Evidence: task ID, project ID, revision, actor, timestamp, inputs, result, reason, evidence references and reviewer where required.
Failure: stop protected action, preserve state, record reason and request authorized resolution. No silent bypass.

## PR-06 — Design and platforms
Governance families: GOV-03, GOV-04, GOV-13.
Inputs: Approved visual baseline, supported platforms.
Procedure: resolve current policy and authorized scope; validate inputs; execute only authorized steps; capture actual result and limitations.
Decision: Verify states, accessibility, motion fallback and platform workflows.
Evidence: task ID, project ID, revision, actor, timestamp, inputs, result, reason, evidence references and reviewer where required.
Failure: stop protected action, preserve state, record reason and request authorized resolution. No silent bypass.

## PR-07 — External adoption
Governance families: GOV-16, GOV-17.
Inputs: Pinned origin, license, permissions, dependencies, benefit, cost.
Procedure: resolve current policy and authorized scope; validate inputs; execute only authorized steps; capture actual result and limitations.
Decision: Audit before installation; distinct install, activation and use authorizations.
Evidence: task ID, project ID, revision, actor, timestamp, inputs, result, reason, evidence references and reviewer where required.
Failure: stop protected action, preserve state, record reason and request authorized resolution. No silent bypass.

## PR-08 — AI orchestration
Governance families: GOV-15, GOV-16.
Inputs: Task constraints, allowed model and tools, budget.
Procedure: resolve current policy and authorized scope; validate inputs; execute only authorized steps; capture actual result and limitations.
Decision: Conventional first; select authorized model; stop on limits or revoked permission.
Evidence: task ID, project ID, revision, actor, timestamp, inputs, result, reason, evidence references and reviewer where required.
Failure: stop protected action, preserve state, record reason and request authorized resolution. No silent bypass.

## PR-09 — Runtime and telemetry
Governance families: GOV-11, GOV-12, GOV-17.
Inputs: Approved environment, workload, thresholds.
Procedure: resolve current policy and authorized scope; validate inputs; execute only authorized steps; capture actual result and limitations.
Decision: Measure actual resources, alert, stop safely; distinguish estimates.
Evidence: task ID, project ID, revision, actor, timestamp, inputs, result, reason, evidence references and reviewer where required.
Failure: stop protected action, preserve state, record reason and request authorized resolution. No silent bypass.

## PR-10 — Evidence and gates
Governance families: GOV-09, GOV-19, GOV-20.
Inputs: Revision-bound evidence and applicability decisions.
Procedure: resolve current policy and authorized scope; validate inputs; execute only authorized steps; capture actual result and limitations.
Decision: Reject missing or stale mandatory evidence; independent review when required.
Evidence: task ID, project ID, revision, actor, timestamp, inputs, result, reason, evidence references and reviewer where required.
Failure: stop protected action, preserve state, record reason and request authorized resolution. No silent bypass.

## PR-11 — Release
Governance families: GOV-13, GOV-18, GOV-20.
Inputs: Candidate artifact, gates, recovery, human approval.
Procedure: resolve current policy and authorized scope; validate inputs; execute only authorized steps; capture actual result and limitations.
Decision: Block unresolved mandatory failures; publish only exact authorized revision.
Evidence: task ID, project ID, revision, actor, timestamp, inputs, result, reason, evidence references and reviewer where required.
Failure: stop protected action, preserve state, record reason and request authorized resolution. No silent bypass.

## PR-12 — Incident and improvement
Governance families: GOV-07, GOV-11, GOV-18, GOV-20.
Inputs: Incident ID, affected scope, authorized recovery.
Procedure: resolve current policy and authorized scope; validate inputs; execute only authorized steps; capture actual result and limitations.
Decision: Contain within authorization; preserve evidence; track remediation and revalidation.
Evidence: task ID, project ID, revision, actor, timestamp, inputs, result, reason, evidence references and reviewer where required.
Failure: stop protected action, preserve state, record reason and request authorized resolution. No silent bypass.

## Status
Candidate protocol contracts, not executable implementations. Individual acceptance mapping, measurable limits, independent review and sandbox execution remain pending. No additional spending or installation authorized.
