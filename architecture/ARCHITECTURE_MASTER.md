# Architecture Master — candidate specification
## Deployment decision
Start with a local modular core, command-line interface and versioned open-format registries. No mandatory server, database engine, AI subscription or network connection for essential policy evaluation. Select runtime and persistence implementation after technical review. Public templates contain synthetic examples only; project data lives outside the public framework.
## Logical ownership
- Governance Core: CTL-01-01, CTL-01-04, CTL-01-02, CTL-01-03, CTL-19-01, CTL-06-01, CTL-19-04, CTL-06-02, CTL-06-03, CTL-06-04, CTL-19-02, CTL-19-03
- Engineering Core: CTL-02-01, CTL-02-02, CTL-02-03, CTL-02-04, CTL-08-01, CTL-08-02, CTL-08-04, CTL-08-03, CTL-14-01, CTL-14-02, CTL-14-03, CTL-14-04
- Design & Motion: CTL-03-01, CTL-03-02, CTL-03-03, CTL-03-04, CTL-04-01, CTL-04-03, CTL-04-02
- Memory & Knowledge: CTL-10-01, CTL-10-03, CTL-10-02, CTL-05-01, CTL-05-04, CTL-05-02, CTL-05-03
- Security & Quality: CTL-07-01, CTL-07-03, CTL-20-03, CTL-20-01, CTL-09-01, CTL-09-05, CTL-20-02, CTL-09-04, CTL-07-02, CTL-07-05, CTL-07-06, CTL-07-04, CTL-09-02, CTL-09-03, CTL-20-05, CTL-20-04
- AI & Extensions: CTL-15-01, CTL-15-02, CTL-15-03, CTL-15-04, CTL-16-01, CTL-16-02, CTL-16-03, CTL-16-04, CTL-16-05, CTL-16-06, CTL-16-07
- Infrastructure & Data: CTL-17-01, CTL-12-01, CTL-17-03, CTL-17-04, CTL-12-02, CTL-12-03, CTL-11-01, CTL-11-02, CTL-17-02, CTL-11-03, CTL-11-04
- Release & Recovery: CTL-18-01, CTL-18-02, CTL-18-03, CTL-18-04, CTL-13-01, CTL-13-02, CTL-13-03, CTL-13-04
## Shared contracts
- Master Control Engine: accepts task ID, project ID, revision, scope and risk; returns decision, reasons and evidence references.
- Permission Controller: evaluates actor, action, resource, destination, authorization and expiry; deny unknown protected actions. Enforcement must be at actual execution boundary, not merely agent instructions.
- Configuration Registry: resolves versioned policy and project configuration without weakening mandatory governance.
- Evidence Registry: stores revision, input hashes, procedure, environment, actual result, limitations, actor and reviewer; verifies integrity and freshness.
- Environment Controller: resolves authorized workspace and isolated test environment; rejects cross-project access.
- Recovery Engine: verifies checkpoint and recovery plan before protected changes; records recovery results.
- Dependency Registry: records resolved versions, origin, license, compatibility and audit state.
- Telemetry Controller: records observed consumption, estimates separately, enforces available limits and reports unavailable enforcement.
- Quality Gate Engine: evaluates applicable mandatory checks against verified evidence, never substitutes score for required pass.
## Execution lifecycle
Request -> policy and scope -> risk and authorization -> checkpoint where required -> isolated execution -> validation -> evidence -> gate decision -> authorized integration. Publication separately requires human approval. Unknown or unavailable mandatory enforcement blocks protected action.
## State and concurrency
Use stable IDs, immutable revision references, atomic writes or transactions, conflict detection and explicit state transitions. Separate policy, operational records and secrets. Never place credentials or private records in public Git. External adapters are untrusted and constrained by execution permissions.
## Implementation phases
P0-P5 follow PRIORITY_DEPENDENCY_REGISTRY.json. Dependencies are candidate build order, not exhaustive runtime graph. Begin with deterministic policy and evidence contracts; introduce external integrations only after audit.
## Acceptance
Architecture is a draft, not implementation. Independent review must confirm contracts, data schemas, actual enforcement, failure handling, recovery, applicability and cross-component dependencies before protected operation. No real projects before Master homologation.
