# OntoOps learning roadmap

Suggested pace: 12 weeks, 5–7 hours per week; advance when the deliverables work, not simply when time elapses.

**Direction:** OntoOps builds semantic infrastructure for existing agents. The first useful milestone is evidence-backed, read-only business question answering over one bounded synthetic domain. See the [research direction](research/01-agent-native-business-architecture.md).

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

Follow the [Chapter 3 lesson outline and checklist](learning/04-practical-ontology-engineering/00-outline.md) in order. Complete each lesson's theory before its artifact; park unrelated topics for their scheduled lesson.

Study SPARQL, TBox/ABox/RBox, mappings, virtual versus materialized graphs, entity resolution, provenance and temporal validity.

Build: one synthetic FedEx-style carrier invoice auditing vertical slice for one fictional customer. Start with scope, competency questions, concepts and relationships; create RDF/OWL and SHACL artifacts, then a queryable graph connected to synthetic relational data and contract evidence. Keep normalization, deterministic auditing and operational workflows separate from semantic modeling. No production data or carrier integrations.

Acceptance: answer competency questions deterministically, trace facts to their sources and keep tenant identities isolated.

References: [SPARQL](https://www.w3.org/TR/sparql11-query/), [R2RML](https://www.w3.org/TR/r2rml/), [Ontop](https://github.com/ontop/ontop).

## Phase 4 — Operational ontology (weeks 7–8)

Follow the [Chapter 4 lesson outline and checklist](learning/05-operational-ontology/00-outline.md) after Chapter 3 prerequisites are met.

Study actions, functions, preconditions, postconditions, state machines, authorization, approval policies, idempotency, events and decision provenance.

Build: explicit business capability contracts and deterministic read-only calculations first; an optional small governed action adapter with simulated claim submission only after read-only tests pass. Operational definitions are a custom extension, not an OWL standard.

Acceptance: discover and invoke read-only capabilities and trace their results to evidence. If simulated writes are enabled, reject unauthorized, duplicate or unverified submissions; enforce approval thresholds; record outcomes and evidence.

Reference: [Palantir Ontology overview](https://www.palantir.com/docs/foundry/ontology/overview).

## Phase 5 — Semantic access and existing agent integration (weeks 9–10)

Study tool discovery, schema generation, semantic retrieval, MCP, evidence-grounded answers, access control and evaluations.

Build: expose OntoOps knowledge and deterministic capabilities through a read-only MCP server. Connect existing compatible agent clients (for example Claude Code or Codex), rather than building a custom agent loop. Optionally add explicitly governed simulated actions after read-only tests pass.

Acceptance: answer competency questions with traceable evidence, handle missing and conflicting facts, and enforce access boundaries. Compare the same model with ordinary database/API access and with semantic access.

## Phase 6 — Comparative evaluations and bounded operation experiments (weeks 11–12)

Study evaluation design, decision context, feedback, uncertainty, idempotency, escalation and reconciliation as relevant to the research question.

Build: matched evaluation fixtures comparing existing agents using conventional tools, semantic context and modeled business capabilities. Optionally evaluate externally orchestrated simulated recovery tasks with explicit authority; do not build a general agent runtime.

Acceptance: assess answer correctness, traceability, abstention, token/tool usage and maintenance cost on held-out tasks. For any simulated write experiment, test duplicate events, unavailable APIs, conflicting terms and authorization. Report negative results and limitations.

## Engineering approach

Start with Python, RDFLib, an OWL reasoner, pySHACL and pytest as learning tools; add PostgreSQL, mapping adapters and an MCP server when justified. Keep interfaces and storage replaceable; compare standards-based and simpler alternatives. Existing agents are consumers, not a custom runtime deliverable. Use synthetic data exclusively. Extract generic framework components after validating the reference application.

## Learning cycle

Problem → first principle → history → formal definition → implementation → experiment → application → teach-back.

No production readiness or real-world autonomy is claimed.
