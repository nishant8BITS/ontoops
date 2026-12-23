# Chapter 3 — Practical ontology engineering: learning notes

**Checkpoint:** 23 December 2026  
**Status:** Theory covered (Lessons 1–9). Implementation and acceptance tests are still pending.  
**Reference:** [Synthetic invoice audit case](../../examples/fedex-invoice-audit/README.md) · [Chapter outline](00-outline.md) · [Implementation plan](02-implementation-plan.md)

## The fundamental question

How do we turn fragmented business knowledge into a coherent, machine-interpretable environment for existing AI agents?

Our guiding vision remains:

> We don't build the intelligence. We build the business understanding that intelligence operates on.

Ontology defines the shared meanings. Semantic infrastructure additionally connects authoritative sources, identities, rules, facts, evidence, validation and capabilities. The knowledge graph is a logical representation of connected knowledge; its physical storage can be distributed. None of these layers requires a new general-purpose agent runtime.

## Lesson 1 — Problem and scope

Start with the business problem, not a graph database or a vocabulary of every concept an enterprise might have. A finance manager wants to audit billed transportation charges against contractual expectations and explain the results.

Agreed initial boundary:
- Invoices and invoice lines; invoice line is the primary monetary audit grain.
- Shipments have independent identity and lifecycle: a shipment may exist without an invoice.
- Carrier contracts, rate card versions, transportation charges and surcharges.
- Audit findings and discrepancies.

Defer claims, payments, settlements, unrelated accounting, autonomous action and generic framework development. Use only synthetic business data.

## Lesson 2 — Competency questions

Define what a useful model must answer before choosing its classes and relationships.

| ID | Question | Required qualification |
|---|---|---|
| CQ-01 | How much have we been overcharged? | Scope, currency, verified amount, missing evidence, coverage; no double counting |
| CQ-02 | Which invoices and shipments have discrepancies? | Identify affected lines and distinguish confirmed findings from unknowns |
| CQ-03 | Why were we overcharged? | Explain rule and calculation differences; distinguish inferred dependency from proven causal history |
| CQ-04 | What was the expected cost based on the contract? | Select the correct version and applicable rate using dispatch time; report unknown if unresolved |
| CQ-05 | What evidence supports each finding? | Trace source rows/documents, rule and model versions, calculation inputs and missing facts |

Competency questions govern modeling depth, can expose gaps later, and should become regression tests. They are not guaranteed to be complete at the beginning. Precise executable acceptance criteria remain an implementation task.

## Lesson 3 — Knowledge acquisition

Enterprise knowledge is not only rows in a database. It includes:
- Factual knowledge: invoices, shipment measurements, dates and charges.
- Structural knowledge: what the concepts mean, relationships and identity.
- Procedural knowledge: rate selection, surcharge formula, rounding and exceptions.
- Decision knowledge: recorded conclusions, evidence, authority, policy and actual rationale when available.

Find and assess sources with domain experts. A document may be authoritative for contractual rules, an invoice system for billed amounts, and a shipment system for dispatch facts. Authority is assertion-specific, not assigned to a single system for every fact. Preserve disagreement and uncertainty rather than invent a resolution.

**Design principle:** Enterprise knowledge is fragmented not only across storage systems, but also across representations, meanings, identities, time and authority. Ontology provides the shared semantics; semantic infrastructure reconciles these fragments into a coherent business understanding, exposing unresolved gaps.

The initial CSV case is deliberately simple. The next fixture will keep the same core business facts but distribute them across PDF contract, Excel rate cards, shipment CSV and relational invoices. Do not copy production documents or data.

## Lesson 4 — Conceptual ontology design

Model business concepts rather than mechanically turning every source table into a class.

Key decisions from our discussions:
- InvoiceLine is the audit and aggregation grain; Invoice groups lines.
- Shipment is independent of Invoice and can be referenced by multiple lines.
- Contract and versioned RateCard are separate concepts; rates have validity and applicability conditions. The dispatch date, not the invoice date, selects the version in the synthetic contract.
- AuditFinding represents an assessment outcome: correct, discrepant or unknown. A discrepancy represents a supported mismatch, not any audit finding.
- Model transport and fuel monetary differences separately. Fuel expected cost depends on expected transport cost. Aggregate unique line differences, never sum both a parent summary and its constituent findings.
- Represent a computational dependency (e.g. calculatedFrom) separately from a claim of actual causation (causedBy). A numerical match does not prove what the carrier's system actually did.
- Relationships may deserve independent identity when they have attributes, evidence or temporal lifecycle. Model roles separately from the enduring identity of the organization playing them.

The exact class hierarchy, relation names, cardinalities and constraints will be reviewed during implementation. Do not introduce classes that have no justified semantics or competency question.

## Lesson 5 — Formal ontology

A conceptual design can be translated into machine-interpretable artifacts.

| Responsibility | Candidate representation |
|---|---|
| Individual assertions (ABox) | RDF triples |
| Class and property definitions (TBox) | RDFS / OWL |
| Relationship semantics (RBox; terminology varies with formalism) | OWL property axioms |
| Readable RDF serialization | Turtle |
| Data conformance | SHACL |
| Graph queries | SPARQL |

Reasoning axioms are not the same as validation constraints. A necessary condition does not automatically classify every matching individual; open-world absence of an assertion is not evidence that it is false. Use explicit scoped completeness assumptions where appropriate.

The learning exercises were completed conceptually; no Chapter 3 ontology file has been validated yet. RDF/OWL etc. are a useful candidate experiment, not an irrevocable architectural choice.

## Lesson 6 — Semantic mapping and entity resolution

Mapping specifies which source fields/records mean which business concepts and how source identities connect. Normalization changes representation (format, type, units); semantic mapping establishes meaning; entity resolution establishes whether records refer to the same thing.

Example: tracking_no in an invoice export and parcel_id in shipment data can identify the same shipment under an explicit carrier/account scope. Do not assume a tracking string is globally unique.

Actual weight and chargeable weight may both be numeric kilograms but mean different things. Do not silently substitute one for the other. Keep source values and transformation lineage; resolve conflicts by explicit domain policy or report unknown.

Source-specific adapters can parse tables, documents, files or APIs and map to shared concepts. A mandatory centralized normalized copy is not necessary and would create additional synchronization and maintenance cost.

## Lesson 7 — Knowledge graph construction

Three construction patterns:
- Materialized: store a mapped copy of facts.
- Virtual: resolve facts from existing sources at query time.
- Hybrid: combine these according to workload, freshness, availability and reproducibility.

Our proposed architecture for the learning project:

| Knowledge | Source | Preferred pattern |
|---|---|---|
| Invoice lines | PostgreSQL | Virtual |
| Contract terms | PDF (and structured rate cards) | Materialized, versioned extraction |
| Historical audit decisions | Decision/evidence records | Materialized |
| Current shipment information | API in the target design; CSV for the fixture | Virtual |

For a historical audit, retain the exact evidence version or a reproducible snapshot even when current facts are virtual. A live API alone cannot necessarily reproduce the past. This is a proposed design, not an implemented architecture.

> Unify meaning without requiring unified physical storage.

## Lesson 8 — Reasoning, validation and querying

Separate four responsibilities:
1. Reasoning derives classifications and relationships supported by axioms and facts.
2. Validation checks data against explicit requirements and reports violations.
3. Deterministic business computation selects contractual rates, computes charges, and aggregates monetary findings.
4. Querying retrieves supported answers and evidence.

Example: missing chargeable weight prevents rate selection under the fixture policy. It is not a zero weight, a correct charge or proof of a discrepancy. A validation report can identify missing mandatory audit inputs while retaining the source record.

Recommendation for implementation: expose deterministic, scoped financial calculations (e.g. get_total_overcharge) with coverage and evidence, rather than relying on an LLM to traverse raw findings and sum amounts correctly. The LLM can interpret intent and explain the result. This recommendation was discussed; the corresponding implementation choice and test remain open.

## Lesson 9 — Provenance, modularization and evolution

Provenance records where a claim came from and how it was derived. For each audit finding retain source IDs/versions, relevant document location, applicable contract/rate version, calculation inputs, rule/software version, assessment time and evidence.

Distinguish:
- Valid/event time: when a fact applied or an event occurred in the business.
- Knowledge/record time: when the system learned or recorded it.
- Rule/model version: which semantics and computation were used.

An enterprise knowledge system should represent not only what the business knows, but also how it knows it, when it learned it and how that knowledge changed.

**Agreed historical correction exercise:** On December 5 a finding reports EUR 24 overcharge. On December 15 corrected shipment evidence changes the conclusion. Preserve both findings, connect the new one to the previous one with supersedes, and retain their respective evidence. The old finding is a historical assertion, not a second current truth. The newer finding becomes current only once accepted under the applicable review policy. Current aggregates exclude superseded findings; historical queries must use the appropriate knowledge-time cutoff. This is a separate illustrative scenario, not a modification of the baseline CSV answer key.

Potential modules: billing, shipment, contracts/rates, audit, provenance. Use shared identities and explicit dependencies; avoid premature fragmentation. Changes to ontology definitions, mappings, rules and instance facts are distinct. Review changes, version artifacts, run competency-question regression tests, preserve historical interpretation and plan migration/rollback.

## Revisitable design principles

1. Business problem and competency questions precede technology choice.
2. Shared semantics do not require a shared physical database.
3. Data format, meaning, identity, time and authority are separate integration concerns.
4. Missing evidence is not a negative fact or a successful audit.
5. Keep deterministic computation and subsequent action authorization outside the LLM.
6. Evidence-backed explanations are not automatically causal explanations.
7. Preserve historical findings and reproducible evidence; do not overwrite history.
8. Treat ontology as an evolving, testable model, not a finished universal description of the world.
9. Keep the semantic model independent of MCP and the agent provider.
10. Measure semantic value against simpler baselines before generalizing.

## Next checkpoint

Work through the [implementation plan](02-implementation-plan.md), one artifact and acceptance test at a time. The existing CSV case is the reproducible baseline; heterogeneous inputs, formal ontology, mappings, hybrid graph, calculations, validation, provenance and executable tests are still pending. Chapter 4 starts after this practical foundation.
