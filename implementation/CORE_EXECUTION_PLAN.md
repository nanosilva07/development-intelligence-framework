# Core execution plan — preparation only
Entry gate: independent review of architecture, protocols, criteria and reuse; resolved blocking findings; approved scope and applicable thresholds. Do not implement before entry gate is met.
Candidate runtime: Python 3.11+ standard library, CLI, JSON registries; no dependency installation assumed. Evaluate portability and persistence before selection.
P0: policy resolution, project isolation, authorization, budget denial, requirement state, evidence and initial gate evaluator. Test denial paths before any protected action.
P1: engineering checks, safe diffs, checkpoints, recovery, security and dependency inventory.
P2: persistence, context, telemetry, integration contracts.
P3: design and platform adapters as applicable.
P4: AI and extension adapters after audit and authorization.
P5: independent audit, indicators and release.
Use PRIORITY_DEPENDENCY_REGISTRY.json for exact control sequence. Each change requires task ID, requirement/control links, scope, risk, baseline, test plan, actual evidence and review. Never claim a policy evaluator is an OS sandbox. External enforcement must be tested at execution boundary. No real projects or paid services.
