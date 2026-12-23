# Chapter 3 — Practical ontology engineering and knowledge graphs

**Fundamental question:** How do we transform fragmented business knowledge into a coherent, machine-interpretable representation that existing AI agents can consume?

**Scope:** One fictional customer, one FedEx-style carrier, contractual invoice auditing, synthetic data only. Read-only evidence-backed question answering is the first milestone. No production integrations, autonomous actions or generic framework.

## Reference case

Use the [shared synthetic invoice audit case](../../examples/fedex-invoice-audit/README.md) throughout Chapters 3–6. It includes carrier invoice lines, independent shipment data, two contract rate versions, fictional contract terms, intentionally missing evidence and a manually derived answer key. Treat the answer key as evaluation-only, not an agent input. Expand only when a lesson calls for a new scenario.

## Learning notes and implementation

- [Consolidated learning notes and design decisions](01-learning-notes.md)
- [Step-by-step practical implementation plan](02-implementation-plan.md)

## Study method

Follow lessons in order. For each, complete the theory (problem, first principles, definitions, relevance to OntoOps), then the corresponding artifact, then tests or a teach-back. Record modeling questions that belong to later lessons in the parking lot instead of interrupting the current lesson. Revisit earlier decisions when competency questions or evidence require it.

## Sequence

| Lesson | Theory and learning objective | Practical artifact | Completion criterion |
|---|---|---|---|
| 1. Problem and scope | Define the business objective, boundaries, stakeholders and exclusions | scope.md | Explain why each included domain is needed and what is deliberately excluded |
| 2. Competency questions | Turn stakeholder needs into answerable questions with precise scope, time, units and evidence expectations | competency-questions.md | Specify expected answers, unknown cases and acceptance tests |
| 3. Knowledge acquisition | Discover vocabulary, data sources, contracts, rules, code, tacit knowledge and decisions; assess conflicting sources and authority | knowledge-inventory.md | Trace each important concept and rule to an evidence source or identify a gap |
| 4. Conceptual ontology design | Entity identity, classes, properties, relationships, roles, taxonomy, parthood, cardinality, time and domain assumptions | conceptual-model.md and diagram | Explain how the model supports the competency questions, justify modeling boundaries |
| 5. Formal ontology implementation | TBox (class axioms), ABox (individual assertions), RBox (relationship axioms), namespaces, OWL/RDFS/RDF and serialization; distinguish axioms from constraints | ontology.ttl, sample instances | Parse valid artifacts, demonstrate subclass inference and document chosen semantic expressivity |
| 6. Semantic mapping and entity resolution | Source-to-concept mappings, identifiers and identity matching, normalization vs semantics, unit/currency conversions, R2RML or explicit adapters | Mapping definitions and fixtures | Connect sources without accidental identity merges; preserve source references |
| 7. Knowledge graph construction | Materialized, virtual and hybrid graphs, query and update trade-offs, storage independence | Queryable synthetic graph and loader/query adapter | Construct or access the same facts reproducibly from source fixtures |
| 8. Reasoning, validation and querying | Entailment, consistency vs conformance, SHACL, SPARQL, unknown vs false, deterministic calculations | Shapes, queries, calculation functions and tests | Answer competency questions and handle invalid, missing and contradictory information correctly |
| 9. Provenance, modularization and evolution | Evidence lineage, validity time vs knowledge time, rule/model versioning, modular boundaries, regression and migration | Provenance model and versioned ontology | Explain historical findings with original evidence; demonstrate a controlled change with regression checks |

## Current learning checkpoint (23 December 2026)

Theory progress (separate from implementation):

- [x] Lesson 1 — initial scope and business problem.
- [x] Lesson 2 — initial competency questions.
- [x] Lesson 3 — knowledge acquisition and heterogeneous source considerations.
- [x] Lesson 4 — conceptual design and audit finding modeling.
- [x] Lesson 5 — formal ontology concepts and exercises.
- [x] Lesson 6 — semantic mapping and identity.
- [x] Lesson 7 — virtual, materialized and hybrid knowledge graphs.
- [x] Lesson 8 — reasoning, validation, querying and computation theory.
- [x] Lesson 9 — provenance, temporal knowledge and superseding historical findings.

Practical progress:

- [x] V1 synthetic CSV reference data and manual expected answers.
- [ ] Step 1 — V2 heterogeneous fixture and source inventory (next).
- [ ] Steps 2–8 — precise competency tests, conceptual and formal model, mappings, graph, reasoning, validation, provenance and regression tests.

Theory coverage is not evidence that the implementation is complete. See the [implementation plan](02-implementation-plan.md) for individual acceptance gates.

## Initial agreed scope and questions

Include invoices and invoice lines, shipments (independent identity and lifecycle), carrier contracts and rate cards, transportation charges/surcharges, findings and discrepancies. Defer claims, payments and settlements; exclude unrelated warehouse and accounting operations.

1. How much have we been overcharged?
2. Which invoices and shipments have discrepancies?
3. Why were we overcharged?
4. What was the expected cost based on the applicable contract?
5. What evidence supports the findings?

During practical implementation, refine the questions with currency, time period, aggregation grain, verified vs unknown findings, and expected evidence.

## Parking lot

- Implementation: test separate dependent monetary discrepancies without double-counting; distinguish computational dependencies from evidence-backed causal claims. Independent surcharge-error attribution remains a separate extension scenario.
- Chapter 4: business capabilities, policies, decision records and optional simulated actions.
- Chapter 5: MCP integration with existing agents.
- Chapter 6: controlled comparisons against non-ontology baselines.
- Research: custom DSL or visual editor, agent-proposed ontology changes, and generalized semantic infrastructure. No premature framework implementation.

## Exit criteria

A small, reproducible RDF/OWL-based experiment (or explicitly justified alternative) connects synthetic invoice, shipment and contract data, supports the five competency questions, and demonstrates inference, validation, provenance and correct handling of incomplete evidence. No claim of production readiness.
