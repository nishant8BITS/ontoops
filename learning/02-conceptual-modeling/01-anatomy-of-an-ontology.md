# The anatomy of an ontology

## Learning objective

Understand what an ontology is made of, why each component exists, and how these components support reliable agents. Start with conceptual modeling before choosing a storage technology or formal language.

## 1. From reality to semantics

Reality → conceptualization → explicit ontology → instance knowledge.

An ontology specifies the concepts, relationships and axioms of a domain. A knowledge graph can express facts using those concepts; mappings connect those facts to sources. These are complementary concerns, not a mandatory technology stack.

Consider a fictional supplier issuing an invoice for EUR 900 when the applicable contract specifies EUR 700. We want to identify and recover the overcharge.

## 2. Core building blocks

| Component | Fundamental question | Example |
|---|---|---|
| Entity | What thing are we referring to? | A particular invoice |
| Identity | What makes it the same thing across representations and time? | Invoice identity across ERP and audit systems |
| Class | What kind of thing is it? | Invoice |
| Individual | Which particular instance is it? | INV-123 |
| Data property | What literal value describes it? | Invoice amount |
| Relationship (object property) | How does it relate to another entity? | issuedBy |
| Taxonomy | How are kinds of things classified? | Overcharge is a kind of Discrepancy |
| Mereology | How do parts relate to wholes? | Invoice line is part of an invoice |
| Role | What context-dependent function does a thing perform? | Organization acts as supplier to a buyer |
| Event | What happened? | Invoice issued |
| State | What condition holds? | Claim pending |
| Time | When does a fact or state hold? | Contract terms effective on shipment date |
| Axiom | What assertion holds in the model? | Every Overcharge is a Discrepancy |
| Constraint | What data or behavior is acceptable? | A submitted claim must reference evidence |
| Inference | What follows from asserted knowledge? | An instance of Overcharge is also a Discrepancy |

These are useful modeling concepts, not fifteen mandatory constructs of a single ontology language. Inference is a process, not a stored entity type. Some concepts (such as time and roles) require explicit modeling patterns.

## 3. A small conceptual ontology

```mermaid
classDiagram
  class Organization
  class Invoice
  class InvoiceLine
  class Contract
  class Discrepancy
  class Overcharge
  class Claim
  Invoice --> Organization : issuedBy
  Invoice *-- InvoiceLine : contains
  InvoiceLine --> Contract : governedBy
  InvoiceLine --> Discrepancy : hasDiscrepancy
  Discrepancy <|-- Overcharge
  Claim --> Discrepancy : seeksRecoveryFor
```

This diagram is a human-readable conceptual artifact, not yet a formal ontology. The links do not specify all cardinalities or temporal conditions. Composition is an illustrative design choice, not a universal invoice rule.

## 4. First deep dive: entity and identity

An entity is something we choose to refer to in the domain. Identity concerns whether two references denote the same thing.

Suppose four systems contain these fictional records:

| Source | Local identifier | Name |
|---|---|---|
| ERP | V-100 | Example Logistics GmbH |
| Audit application | S-42 | Example Logistics |
| Invoice | DOC-81 | EXAMPLE LOGISTICS GMBH |
| Contract | C-12 | Example Logistics Germany |

A record is not the organization itself. The four names may refer to one legal entity, or to distinct entities within a group. Similar names are evidence, not proof.

Distinguish:
- Real-world identity: the particular legal organization.
- Source identity: an identifier scoped to a system and tenant.
- Canonical identity: a stable identifier assigned by our integration layer.
- Identity resolution: the evidence-based process of linking source records to canonical entities.

A legal registration identifier, including jurisdiction, may provide strong evidence. Name similarity alone should produce an unresolved candidate, not an automatic merge. A name change does not necessarily create a new organization; a merger or subsidiary relationship does not necessarily establish sameness.

For multi-tenant systems, source references must be tenant-scoped and cross-tenant linking must not happen implicitly.

## 5. Why this matters for agents

If an agent links an invoice to the wrong legal organization, it may retrieve the wrong contract, calculate an incorrect discrepancy or submit a claim to the wrong party.

The correct response to uncertain identity may be to obtain evidence or escalate, rather than guess.

Ontology defines the meaning of Organization, Invoice and issuedBy. Mapping and resolution services establish particular links. The agent runtime enforces operational permissions and preconditions.

## 6. Practical exercise (no LLM or database required)

Create a small fictional dataset with two organizations, three invoices and two contract versions. Include a name change, similar names for distinct organizations, and one unresolved issuer.

Write down:
1. Which entities exist independently of their records?
2. Which identifiers are local versus canonical?
3. Which relationships can be asserted with evidence?
4. Which facts remain unknown?
5. Which contract version applies at the relevant business date?
6. Should the discrepancy be a property or an entity with identity and lifecycle?

Record each modeling decision, its rationale, and an alternative considered.

## 7. Competency questions and acceptance criteria

- Can we identify the legal issuer of each invoice, or explicitly report uncertainty?
- Can we distinguish two similarly named organizations?
- Can we retrieve the relevant contract version for an invoice line?
- Can we trace every asserted issuer link to its evidence?
- Can we prevent a claim from proceeding when issuer identity is unresolved?

The first four test knowledge and integration. The last tests a future operational runtime, not the ontology alone.

## 8. Teach-back

Explain in your own words the difference between entity, class, individual, source record and identity. Explain why a primary key does not by itself establish real-world identity.

## Learning recap — 15 December 2026

Progress: Lessons 1–3 covered (six of the fifteen foundational concepts). These notes capture our conceptual understanding and design decisions, not a completed implementation.

### 1. Six concepts to remember

| Concept | Mental model | Example |
|---|---|---|
| Entity | A thing we refer to in the domain | A particular organization |
| Identity | What establishes sameness and distinctness across time and representations | A company can change its name without becoming a different legal organization |
| Class | A category of individuals | Organization |
| Individual | A particular member of a class | A hypothetical organization, Carrier A |
| Data property | Connects an individual to a literal value | Invoice amount = 900 |
| Object property | Connects individuals | Invoice issuedBy Carrier A |

An entity is not its database record. Multiple records may denote the same entity, and similar names do not prove identity. Entity resolution requires evidence.

### 2. Important modeling principles

**Kinds versus roles.** A carrier can be a supplier to one organization and a customer of another without changing identity. Supplier and Customer are contextual roles. They can also be represented as classes defined by relationship-based conditions when useful. A role is the capacity in which an entity participates; a relationship connects entities; an activity describes what happens.

**Relationship reification.** Start with a simple relationship such as Carrier A suppliesTo Buyer B. If we need to describe an agreement's start/end dates, status, contract, obligations, or independently reference and distinguish multiple arrangements, introduce a SupplyRelationship class and instances. Some graph models support edge properties directly; an entity is a semantic design choice, not a requirement merely because a relationship has attributes.

**Literal versus entity.** A shipment's origin can begin as the string "Berlin" if the only requirement is display. If the system must identify cities, connect them to countries, distinguish places with the same name or reason about tariff zones, a City individual may be more appropriate. Additional properties alone are not the deciding factor: identity, relationships, meaning and intended use matter.

**Avoid premature abstraction.** Model enough of the domain to answer the questions that matter. Don't attempt to model every possible detail of reality in advance.

### 3. Competency questions drive modeling granularity

Competency questions describe what a system using the ontology should be able to answer. They serve as design requirements and can become regression tests.

| Version | Competency question | Model |
|---|---|---|
| v1 | Where did this shipment originate? | origin = "Berlin" |
| v2 | Which shipments originated in Germany? | Shipment hasOrigin City; City locatedIn Country |
| v3 | Which tariff zone and applicable agreement govern this shipment? | City linked to tariff zones; relevant agreements, service scope and effective dates modeled |

The last version is illustrative: a city can belong to different tariff zones under different agreements or periods, so a universal City-to-zone link may be insufficient.

### 4. Ontology evolution

We cannot anticipate every competency question. Ontology engineering is iterative:

Identify questions → model → validate → discover gaps → evolve → repeat.

Evolution may entail adding classes, changing definitions, refining relationships and axioms, replacing literal values with entity references, or deprecating concepts.

Version the ontology, record the rationale for changes, update mappings and instance data where necessary, and retest competency questions, inferences and agent behavior. Maintain semantic compatibility deliberately.

### 5. Agentic AI implications

- Resolve identity before retrieving contracts or performing financial actions.
- Represent contextual relationships when an agent must distinguish obligations, dates and counterparties.
- Explicit relationships enable deterministic navigation and reasoning instead of relying solely on an LLM's interpretation of text.
- An ontology provides semantics; reliable action execution still requires current facts, business logic, authorization and feedback.

### 6. Questions for active recall

Try answering without looking at the notes:

1. Why is a primary key not necessarily a real-world identity?
2. Can one individual belong to multiple classes? Give a contextual role example.
3. When would you turn a suppliesTo relationship into a SupplyRelationship entity?
4. When is a city name sufficiently represented as a string?
5. How do competency questions determine ontology scope and granularity?
6. What needs to be retested after an ontology evolves?
7. Does a MonetaryAmount need its own independent real-world identity to be useful as a structured value concept? Compare separate amount/currency properties with a MonetaryAmount value object. (Open question to revisit.)

### Remaining Chapter 1 lessons

- [x] Lesson 1 — Entity and Identity
- [x] Lesson 2 — Classes and Individuals
- [x] Lesson 3 — Properties and Relationships
- [ ] Lesson 4 — Taxonomy and Mereology (IS-A vs PART-OF)
- [ ] Lesson 5 — Roles (deeper treatment)
- [ ] Lesson 6 — Events, State and Time
- [ ] Lesson 7 — Axioms, Constraints and Inference

Roles and logical inference have been introduced informally but are not yet studied in depth. No formal ontology language, storage engine or agent implementation is needed for these conceptual exercises.

## References

- [Ontology Development 101](https://protege.stanford.edu/publications/ontology_development/ontology101-noy-mcguinness.html)
- [OWL 2 Primer](https://www.w3.org/TR/owl2-primer/)

## Next lesson

Lesson 4 — Taxonomy and Mereology: distinguish classification (IS-A) from part-whole relationships (PART-OF), and examine which inferences are justified by each.
