# P0 gate and threshold proposal
Status: draft; specific normative approval and independent review required.

## Scope decisions
GOV-07.32: propose applicable only when independent reviewer verifies pinned baseline, unchanged relevant inputs and bounded impact. Otherwise full relevant review required; no incremental shortcut.
GOV-12.15: propose not applicable to P0 container adoption only: local stdlib CLI requires no container; revisit if reproducibility tests fail or deployment topology changes. No official applicability change yet.

## Measurable candidate thresholds
- Exactly 430 unique scope records; zero missing, duplicate or unresolved in-scope mandatory applicability decisions.
- Every in-scope mandatory obligation has explicit positive and negative fixture or justified inspection, expected result and evidence link. Partial obligations split into bounded P0 and deferred remainder, with owner and phase. No coverage inferred from shared control ID.
- Zero failed, stale, invalid, untested or unknown mandatory checks at gate pass. Zero unresolved high/critical findings relevant to entry.
- Windows and Linux: verify same policy outcomes, traversal/link/junction cases as supported; unsupported required test blocks claim. Python 3.11+ candidate; record exact versions.
- Concurrent same-revision writes: exactly one commit and one conflict; interrupted transaction yields intact old or new state. Candidate busy timeout 5000 ms, not a performance SLA.
- Checkpoint restore: exact baseline fixture hashes; zero protected real-project effects. No general RPO/RTO claim.
- Zero additional authorized spend by default; unknown cost denied. No mandatory external package or network service.
- Risk classification: ten fictional cases, two independent classifications, exact agreement on risk and required approvals before policy acceptance.
- No protected side effect unless verified external enforcement exists; P0 does not provide that enforcement.

## PRE11
CTL-18-02 remains P0 for minimal fixture checkpoint and verified rollback. CTL-18-04 remains P1 for full restoration and recovery. No protected mutation before relevant recovery evidence.

## PRE12
Dependency graph is build ordering, not release authorization. QG-10 requires all applicable mandatory checks across QG-01 through QG-09 plus its own checks and verified human authorization. No aggregate override.

## PRE15
QG-03 candidate stages:
A pre-adoption: dependency rights, budget, permissions, architecture and configuration.
B pre-integration: code checks, contract tests, evidence and risk review.
C runtime verification before applicable release: CTL-17-01/02, CTL-15-03, CTL-16-04/05, CTL-12-03. Preventive authorization remains before any action; runtime evidence cannot be claimed at adoption. Unavailable mandatory enforcement blocks activation. Stage applicability and evidence must be recorded individually.
No original registry modified. No tests executed. No closure claimed.
