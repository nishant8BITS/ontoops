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

### Progress at the end of 15 December

- [x] Lesson 1 — Entity and Identity
- [x] Lesson 2 — Classes and Individuals
- [x] Lesson 3 — Properties and Relationships
- [ ] Lesson 4 — Taxonomy and Mereology (IS-A vs PART-OF)
- [ ] Lesson 5 — Roles (deeper treatment)
- [ ] Lesson 6 — Events, State and Time
- [ ] Lesson 7 — Axioms, Constraints and Inference

Roles and logical inference have been introduced informally but are not yet studied in depth. No formal ontology language, storage engine or agent implementation is needed for these conceptual exercises.

## Learning recap — Lessons 4–7 (16–17 December 2026)

### Lesson 4 — Taxonomy and Mereology

Taxonomy organizes kinds of things through subclass (IS-A) relationships; mereology studies parts and wholes. An invoice is a financial document, whereas an invoice line is a component of an invoice, not a kind of invoice.

| Relationship | Example | Reasoning consequence |
|---|---|---|
| subclassOf | RateOvercharge → Overcharge → Discrepancy | Every RateOvercharge is a Discrepancy |
| partOf | Piston P1 → Engine E1 → Car C1 | P1 is part of C1 under transitive parthood at the same time |
| directPartOf | Piston P1 → Engine E1 | P1 is not necessarily a direct part of C1 |
| worksIn | John → Finance Department | Does not establish legal employment by the parent company |
| employedBy | John → Company XYZ | Expresses a distinct employment relationship |

**Learning insight:** John and a car engine can both retain identity when detached from a whole. Independent identity is therefore not the deciding factor when distinguishing membership from composition. Use relationships that capture the intended business semantics. Membership may be modeled as a specialized form of parthood in some ontologies, but employment, assignment and structural composition should not be conflated.

John worksIn Finance and Finance partOf ABC do not entail John employedBy ABC: he could be an external consultant. Transitivity or a property chain must be justified by the meaning of its relations, not by graph connectivity alone. Never infer authorization from a structural link.

### Lesson 5 — Roles

A role describes the capacity in which an entity participates in a context. One organization can supply one buyer and purchase from another without changing identity.

OntoClean distinguishes rigidity (membership essential to every instance) from anti-rigidity (every instance can cease belonging while retaining identity). Person is a typical rigid kind in this modeling framework; Student is a typical anti-rigid role. Teenager is an anti-rigid phase, not a social role. Anti-rigidity alone does not establish a role; contextual dependence matters.

Roles may be represented as classes, relationships, or explicit assignment entities. For example, Supplier can be a role class defined by an appropriate supply relationship. Preserve the counterparty and time when relevant.

**Learning insight:** a plain job-title string cannot adequately answer historical approval questions. Reify an assignment when we need to independently describe its participant, context, validity and authority.

```yaml
roleAssignment: RA-001
assignedTo: Sarah
role: FinanceManager
organization: CompanyABC
validFrom: 2026-01-01
validUntilExclusive: 2026-06-01
approvalLimit:
  value: 10000
  currency: EUR
```

This is illustrative pseudo-YAML, not a standard. For historical approval checks, evaluate the assignment and applicable policy at the approval time, not the current role. Other policies (scope, revocation, segregation of duties, currency, etc.) may apply. Role, responsibility, and authority are distinct; authorization is enforced by the runtime. In a richer model, policy and permission grants have their own versions and validity.

### Lesson 6 — Events, State and Time

| Concept | Question | Example |
|---|---|---|
| Observation | What evidence was available? | An audit found a discrepancy |
| Decision | What was chosen, and with what recorded justification? | Approve under tolerance policy |
| Action | What operation was requested or performed? | Request invoice approval |
| Event | What occurred? | InvoiceApproved, or ApprovalRejected |
| State | What holds at a particular time? | Invoice is approved |

**Learning insight:** storing only the latest status loses the path to that state. Historical events may capture participants, timestamps, state changes and evidence. A failed operation must not generate a success event. Event modeling does not require an event-sourced database architecture.

A DecisionRecord preserves a choice, decision maker, timestamp, evidence, applicable policy version, and recorded rationale; alternatives and outcomes can be linked when known. Decisions can exist without successful execution. Do not invent historical rationales or assume the record is an exhaustive account of reasoning.

**Two temporal dimensions:** a shipment was delivered January 10, but evidence arrived January 20. Both dates matter. Valid time is when a fact applies in the modeled world; transaction time is when a version is stored as knowledge. Receipt time and recording time may differ. At the January 15 audit, delivery was already real but not yet confirmed to the system.

A retroactive rate correction illustrates bitemporality: on January 1 the system recorded EUR 10 effective January 1; on February 1 it recorded a correction to EUR 8 effective January 1. Preserve both recorded versions so we can query what was believed for a business date as of a knowledge date. Two timestamps alone are not full bitemporal history; corrections and version intervals must be retained.

### Lesson 7 — Axioms, Constraints and Inference

| Concept | Example |
|---|---|
| Axiom | Every Overcharge is a Discrepancy |
| Assertion | DISC-123 is an Overcharge |
| Inference | DISC-123 is a Discrepancy |
| Data validation constraint | Each invoice record must identify an issuer |
| Operational policy | Submit verified claims only within granted authority |

Axioms define the permitted interpretations of a model; assertions can themselves be axioms in a formal ontology. Inference derives consequences that follow from premises, not merely plausible predictions. Valid inference can still have false conclusions if its premises are factually wrong.

An OWL existential axiom requiring invoices to have issuers does not by itself reject an invoice with no recorded issuer: the issuer may be unknown. SHACL can enforce a minimum count on the available graph data. Logical consistency, data conformance, and action authorization are distinct. See the [OWL 2 Primer](https://www.w3.org/TR/owl2-primer/) and [SHACL](https://www.w3.org/TR/shacl/).

**Open world:** missing information does not by itself establish falsity. **Closed world:** absence can be treated as false within a defined scope where completeness is assumed. A local closed-world assumption (LCWA) can apply to a particular dataset, relation, customer, workflow or time period without closing the entire ontology. This is an application-level reasoning choice, not a change to OWL's standard open-world semantics.

**Learning insight:** no claim record in the local system does not prove that no external claim exists. A policy requiring exclusive submission through our system is not proof that everyone complies. Distinguish:
- Fact: no matching claim was found in the checked source.
- Completeness assumption: that source covers all relevant claims within a specified scope and time.
- Policy: the action is permitted under specified conditions.
- Runtime control: verifies current evidence and authorization, prevents duplicates (including concurrent attempts), and escalates uncertainty as required.

A verified EUR 200 overcharge is not sufficient by itself to guarantee safe automatic submission. If completeness is uncertain, check relevant external sources or request review. Even under a valid closed-world assumption, enforce all other preconditions.

### Chapter 1 design checklist

- [x] Lesson 1 — Entity and Identity
- [x] Lesson 2 — Classes and Individuals
- [x] Lesson 3 — Properties and Relationships
- [x] Lesson 4 — Taxonomy and Mereology
- [x] Lesson 5 — Roles
- [x] Lesson 6 — Events, State and Time
- [x] Lesson 7 — Axioms, Constraints and Inference

All 15 foundational concepts have been covered conceptually. No formal ontology or runtime is implemented yet.

### Revision questions — Lessons 4–7

1. Why is an invoice line not a subclass of Invoice?
2. Which inference is justified by transitive parthood, and why is direct parthood different?
3. Why doesn't working in a department imply employment by its parent organization?
4. How do rigid kinds, anti-rigid roles and phases differ?
5. Why separate a Role from a RoleAssignment? Which historical policy must be checked?
6. Distinguish an attempted action, an event, a decision record and a state.
7. Why preserve both business-time and knowledge-time versions of a corrected rate?
8. What differs between an existential OWL axiom and a SHACL minimum-cardinality check?
9. How does logically justified inference differ from LLM prediction?
10. Why is an exclusive-submission policy not proof of data completeness? When can a scoped closed-world assumption justify a negative conclusion?
11. What conditions still need to hold before an agent submits a claim?

### Core principles to carry forward

- Model meaning, identity and context before selecting technology.
- Competency questions drive scope; expect ontology evolution.
- Exact relationship semantics determine valid inference.
- Preserve time, evidence, and decision context when required.
- Separate unknown from false, completeness from policy, and reasoning from execution authority.

## References

- [Ontology Development 101](https://protege.stanford.edu/publications/ontology_development/ontology101-noy-mcguinness.html)
- [OWL 2 Primer](https://www.w3.org/TR/owl2-primer/)
- [Mereology — Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/mereology/)
- [An Overview of OntoClean — Guarino and Welty](https://www.loa-cnr.it/Papers/GuarinoWeltyOntoCleanv3.pdf)
- [SHACL](https://www.w3.org/TR/shacl/)

## Next lesson

Chapter 2 — Formal semantics and knowledge representation. Begin with propositions, predicates, variables, quantifiers and entailment, then translate our domain model into RDF, RDFS, OWL and SHACL.
