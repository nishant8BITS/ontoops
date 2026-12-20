# Chapter 4 — Operational ontology and governed business capabilities

**Fundamental question:** How can a machine-interpretable description of a business connect knowledge to executable business capabilities, without confusing understanding, decision-making, permission and execution?

**Prerequisite:** Chapter 3's conceptual model, mappings, queryable graph and evidence-backed question answering. This chapter is important for understanding operational ontology; it does not change OntoOps into a general autonomous agent runtime.

## Study method and scope

Learn the theory for each lesson before implementing its artifact. Reuse the synthetic carrier invoice auditing case. Begin with deterministic read-only calculations and capability discovery. Simulated external writes are an optional later milestone; real carrier APIs, real payments, production credentials and autonomous agent orchestration are excluded.

## Sequence

| Lesson | Theory and learning objective | Practical artifact | Completion criterion |
|---|---|---|---|
| 1. From semantic to operational ontology | Distinguish facts, rules, functions, decisions, actions and effects; understand the boundary with workflow engines and external agents | operational-concepts.md | Explain what the ontology describes versus what the runtime actually does |
| 2. Business capability modeling | Reusable capabilities; inputs, outputs, types, applicable objects, discoverability, read vs write, errors and provenance | capability definitions | Describe and invoke deterministic expected-cost and discrepancy calculations through explicit contracts |
| 3. Action semantics and contracts | Preconditions, postconditions, intended effects, side effects, unknown outcomes and failure modes | action specifications | Distinguish eligibility from authorization and successful execution; specify a simulated SubmitClaim contract |
| 4. State transitions and events | State machines, invariants, events vs commands, attempted actions, observed outcomes, temporal history | state-transition model | Demonstrate allowed and rejected transitions and reconstruct current state from records |
| 5. Policy, authority and governance | Business policy vs logical axiom; roles, contextual authority, approval thresholds, fail-closed behavior, escalation and separation of duties | policy definitions and authorization tests | Enforce authority independently of LLM judgment; deny unauthorized or unknown requests |
| 6. Decision context and provenance | Objective, alternatives, evidence, uncertainty, applicable policy version, actor, recorded justification and outcome | decision-record schema and fixtures | Reconstruct why an audit or claim decision was made without inventing undocumented reasoning |
| 7. Execution guarantees | Transaction boundaries, idempotency, retries, deduplication, concurrency, timeout, reconciliation and compensating actions | Small simulated capability/action adapter and tests | Avoid duplicate effects, handle ambiguous outcomes, record failure and escalation |
| 8. Operational validation and evaluation | Test capability contracts, policies, state transitions, evidence and adversarial inputs; distinguish runtime checks from ontology inference | Test suite and capability coverage report | Demonstrate read capabilities and, if enabled, simulated writes within explicit boundaries |

## Connection to the OntoOps architecture

Semantic knowledge (Chapter 3) → business capability contracts and policies (Chapter 4) → MCP access (Chapter 5) → existing agent clients and comparative evaluation (Chapter 6).

The agent selects or proposes a decision. OntoOps exposes discoverable knowledge and capabilities with evidence and explicit contracts. Deterministic business services and authorization enforce actual effects. A descriptor is not enforcement. MCP is an access mechanism, not the action runtime. Operational ontology is a design approach here, not a standardized OWL action language.

## Completion gates

- [ ] Chapter 3 prerequisites ready.
- [ ] Lessons 1–8 theory covered in sequence.
- [ ] Read-only capabilities implemented and tested.
- [ ] Decision provenance and policy boundaries modeled.
- [ ] Optional simulated action experiment explicitly scoped and tested before exposing any write tool.
- [ ] Chapter 4 recap and revision questions committed.

## Parking lot

Agent planning, autonomous loops, evaluation across frontier models, MCP implementation and production integration belong to later chapters. Do not build a custom agent framework. Revisit any proposed abstraction against the research hypothesis and simpler alternatives.
