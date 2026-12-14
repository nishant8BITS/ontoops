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

## References

- [Ontology Development 101](https://protege.stanford.edu/publications/ontology_development/ontology101-noy-mcguinness.html)
- [OWL 2 Primer](https://www.w3.org/TR/owl2-primer/)

## Next lesson

Classes, individuals, properties and relationships: distinguish a concept from its instances and explore when a relationship should become an entity in its own right.
