# OntoOps learning roadmap

Suggested pace: 12 weeks, 5–7 hours per week; advance when the deliverables work, not simply when time elapses.

## Phase 1 — Conceptual modeling (weeks 1–2)

Study entities, identity, classes, individuals, properties, relationships, taxonomy, mereology, roles, events, state and time. Distinguish reality, conceptualization, ontology and representation. Review the history from philosophical categories to knowledge representation and Gruber's definition.

Build: synthetic enterprise spend vocabulary, scope, competency questions, conceptual model and design decisions.

Acceptance: explain supplier identity across systems, distinguish an invoice from an obligation, and justify whether a discrepancy is an entity.

Reference: [Ontology Development 101](https://protege.stanford.edu/publications/ontology_development/ontology101-noy-mcguinness.html).

## Phase 2 — Formal semantics (weeks 3–4)

Study predicate and description logic, RDF, RDFS, OWL, axioms, entailment, disjointness, cardinality, open-world assumptions and SHACL.

Build: a Turtle ontology, synthetic instances, validation shapes and inference tests.

Acceptance: derive a subclass inference, distinguish missing facts from false facts, and detect invalid records using SHACL.

References: [OWL 2 Primer](https://www.w3.org/TR/owl2-primer/), [SHACL](https://www.w3.org/TR/shacl/).

**Progress (2026-12-19):** [Conceptual chapter and Python experiments](learning/03-formal-semantics/01-formal-semantics-and-reasoning.md) complete; standards-based artifacts and their tests remain pending and will be built alongside Phase 3.

## Phase 3 — Practical ontology engineering, knowledge graphs and semantic integration (weeks 5–6)

Study SPARQL, TBox/ABox/RBox, mappings, virtual versus materialized graphs, entity resolution, provenance and temporal validity.

Build: one synthetic FedEx-style carrier invoice auditing vertical slice for one fictional customer. Start with scope, competency questions, concepts and relationships; create RDF/OWL and SHACL artifacts, then a queryable graph connected to synthetic relational data and contract evidence. Keep normalization, deterministic auditing and operational workflows separate from semantic modeling. No production data or carrier integrations.

Acceptance: answer competency questions deterministically, trace facts to their sources and keep tenant identities isolated.

References: [SPARQL](https://www.w3.org/TR/sparql11-query/), [R2RML](https://www.w3.org/TR/r2rml/), [Ontop](https://github.com/ontop/ontop).

## Phase 4 — Operational ontology (weeks 7–8)

Study actions, functions, preconditions, postconditions, state machines, authorization, approval policies, idempotency, events and decision provenance.

Build: a small action runtime with simulated claim submission. Operational definitions are a custom extension, not an OWL standard.

Acceptance: reject unauthorized, duplicate or unverified submissions; enforce approval thresholds; record outcomes and evidence.

Reference: [Palantir Ontology overview](https://www.palantir.com/docs/foundry/ontology/overview).

## Phase 5 — Agent engineering (weeks 9–10)

Study tool discovery, schema generation, semantic retrieval, planning, tool calling, MCP, human approval and evaluations.

Build: a semi-autonomous agent that investigates discrepancies and prepares claims.

Acceptance: use grounded evidence, obtain approval before simulated submission, and pass tests for missing evidence and adversarial tool requests.

## Phase 6 — Bounded autonomy (weeks 11–12)

Study feedback loops, goals, durable execution, retries, escalation, stopping conditions, reconciliation and evaluation.

Build: a simulated recovery agent that monitors outcomes and adapts within explicit authority.

Acceptance: handle rejected claims, duplicate events, unavailable APIs, conflicting terms and refund reconciliation without unauthorized effects.

## Engineering approach

Start with Python, RDFLib, an OWL reasoner, pySHACL and pytest; add PostgreSQL, mapping adapters, FastAPI, LLM tool calling and durable workflows only when justified. Use synthetic data exclusively. Extract generic framework components after validating the reference application.

## Learning cycle

Problem → first principle → history → formal definition → implementation → experiment → application → teach-back.

No production readiness or real-world autonomy is claimed.
