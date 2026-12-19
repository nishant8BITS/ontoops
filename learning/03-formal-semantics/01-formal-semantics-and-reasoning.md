# Chapter 2 — Formal semantics and reasoning

**Learning sessions:** 18–19 December 2026  
**Status:** Conceptual coverage complete; introductory Python experiments tested. Standards-based ontology implementation remains a practical milestone.

## 1. Why formal semantics?

A domain model names concepts and relationships. Formal semantics makes the consequences of those definitions explicit and reproducible. A reasoning engine derives entailed knowledge rather than guessing likely answers.

| Concept | Question answered | Example |
|---|---|---|
| Proposition | Is a statement true or false? | A shipment arrived |
| Predicate | What is true of a particular entity? | Invoice(INV-001) |
| Quantifier | Which entities does the assertion cover? | Every overcharge is a discrepancy |
| Entailment | What must follow from the axioms and facts? | DISC-001 is a discrepancy |
| Consistency | Can the axioms and facts all be true together? | One discrepancy cannot be both an overcharge and undercharge |

If P implies Q, knowing P establishes Q. Knowing Q does not by itself establish P. Not knowing P does not establish not-P.

## 2. Class hierarchy reasoning

Given RateOvercharge ⊑ Overcharge ⊑ Discrepancy and DISC-001 : RateOvercharge, we infer membership in all three classes. Explicit membership is asserted knowledge; derived membership is inferred knowledge. Inference is not the same as an LLM prediction.

Learner's initial algorithm: start at the individual's declared class and traverse upstream to the target. Multiple inheritance turns a tree into a directed graph; explore every relevant path, not just the first parent. Track visited nodes to terminate when cycles occur. Two mutually subsuming classes have equivalent extensions (not necessarily identical names or concepts in the business vocabulary). Cycles may be logically permissible but reveal a modeling mistake.

A negative reachability result means the positive membership is not entailed by this limited algorithm, not that negative membership has been proved.

## 3. Disjointness and consistency

A single monetary discrepancy, scoped to the same comparison and context, cannot be both Overcharge and Undercharge. An invoice can contain separate discrepancies of both kinds.

A mutex or semaphore prevents simultaneous operations, not contradictory assertions arriving sequentially. Encode disjointness explicitly. Collect all direct and inherited classes, then test disjoint pairs. DISC-003 asserted as RateOvercharge and Undercharge is inconsistent because RateOvercharge entails Overcharge. Report the conflict without choosing which fact is true. Provenance, correction and conflict-resolution policies are separate concerns.

An ontology can also have an unsatisfiable class without an inconsistent knowledge base if no instance of that class is required. Our toy reasoner checks named individual conflicts only.

## 4. Necessary and sufficient conditions

- EligibleForApproval → AmountBelow500: a necessary condition, not a guarantee of eligibility.
- AmountBelow500 → EligibleForApproval: a sufficient condition; this would be a different business rule.
- EligibleForApproval ↔ Invoice AND AmountBelow500 AND Verified AND NotDuplicate: illustrative complete definition.

A finance manager is not necessarily authorized to approve invoices; if the axiom requires an authorized approver to be a finance manager, authorization entails that class. Reversing an implication is affirming the consequent.

Under an open-world assumption, absent information is not false. With the illustrative complete eligibility rule, a known false conjunct rules out eligibility; all true establishes eligibility; otherwise unknown. A system may separately implement a fail-closed authorization policy. Eligibility does not itself execute or authorize an action.

## 5. Description Logic (DL)

DL is a family of formal languages balancing expressivity and automated reasoning. Concepts are classes, individuals are instances, and roles are binary relationships (different from contextual business roles).

| Notation | Meaning |
|---|---|
| A ⊑ B | A is a subclass of B |
| A ≡ B | Same class extension |
| A ⊓ B | Intersection (AND) |
| A ⊔ B | Union (OR) |
| ¬A | Complement (NOT) |
| ∃ r.C | Has at least one r-related member of C |
| ∀ r.C | Every r-related individual belongs to C |

For invoices with complete shipment knowledge, at least one delivered shipment differs from only delivered shipments. An invoice with three delivered shipments belongs to both. An invoice with two delivered and one explicitly not delivered belongs to the existential class only.

**Vacuous truth:** if zero related shipments are known to exist, the universal restriction is satisfied and the existential one is not. Python all([]) is true and any([]) is false. To require nonempty, fully delivered shipment sets, combine existence and universal restrictions. Under the open-world assumption, no recorded links do not establish that there are zero links or that all links are known.

## 6. Standard technology map

| Technology | Question | Example |
|---|---|---|
| RDF | How do we represent statements? | INV-001 issuedBy FedEx |
| Turtle | How do we serialize RDF in readable text? | .ttl file |
| RDFS | How do we express basic vocabulary and hierarchies? | rdfs:subClassOf |
| OWL | How do we encode richer axioms? | owl:disjointWith |
| SHACL | Does a supplied graph conform to a shape? | Required invoice number |
| SPARQL | How do we query an RDF graph? | Retrieve invoices by issuer |
| R2RML | How can relational data be mapped to RDF? | Map invoice rows to IRIs |

RDF is a graph data model, not storage technology. Triples have subjects, predicates and objects; standardized identifiers (IRIs), literal values and blank nodes are used. RDF can be serialized in Turtle, JSON-LD, RDF/XML and other formats. A triple store is one implementation choice, not a prerequisite.

### Minimal synthetic example (Turtle)

```turtle
@prefix : <https://example.org/ontoops/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .

:Invoice a owl:Class .
:Carrier a owl:Class .
:Discrepancy a owl:Class .
:Overcharge a owl:Class ; rdfs:subClassOf :Discrepancy ;
    owl:disjointWith :Undercharge .
:Undercharge a owl:Class ; rdfs:subClassOf :Discrepancy .
:RateOvercharge a owl:Class ; rdfs:subClassOf :Overcharge .
:issuedBy a owl:ObjectProperty ; rdfs:domain :Invoice ; rdfs:range :Carrier .
:invoiceNumber a owl:DatatypeProperty .
:hasAmount a owl:DatatypeProperty .

:FedEx a :Carrier .
:INV-001 a :Invoice ; :issuedBy :FedEx ;
    :invoiceNumber "INV-001" ; :hasAmount 1500 .
:DISC-001 a :RateOvercharge .

:InvoiceShape a sh:NodeShape ;
    sh:targetClass :Invoice ;
    sh:property [
        sh:path :invoiceNumber ;
        sh:minCount 1 ;
        sh:maxCount 1
    ] .
```

A matching SPARQL query:

```sparql
PREFIX : <https://example.org/ontoops/>
SELECT ?invoice ?amount WHERE {
  ?invoice a :Invoice ;
           :issuedBy :FedEx ;
           :hasAmount ?amount .
}
```

Expected result: INV-001, 1500. These snippets are illustrative; separate data, axioms and shapes into artifacts during the next practical milestone. RDFS domain and range infer classes, not required presence. An OWL existential may imply an unnamed filler; a SHACL minimum count checks recorded values in the validation graph. SPARQL does not automatically perform OWL inference; an applicable entailment regime or materialized inferences must be supplied.

## 7. Industry context (December 2026, public documentation)

Ontology is a discipline, not a mandatory RDF/OWL stack. Products may implement custom semantics, storage and APIs; interoperability does not guarantee equivalent reasoning. The following classification is a learning aid, not a formal taxonomy.

| Platform | Primary emphasis | Implementation notes |
|---|---|---|
| Palantir Foundry | Operational decision-making | Objects, links, actions, functions, security and SDKs; its own backend |
| Databricks Unity Ontology | Governed enterprise context | Domains, pages, snippets, metrics and APIs; announced RDF/OWL exchange support should not be confused with completed formal reasoning |
| Databricks Labs OntoBricks | Formal semantic integration | OWL/RDFS, R2RML, OWL 2 RL, SHACL, SPARQL and GraphQL |
| NVIDIA Auto Ontology | Grounded agentic analytics | SQL-backed semantic mappings, metrics, lineage, PostgreSQL/pgvector and Ossie |
| Helix Foundry / HelixDB | Knowledge graph construction and retrieval | Labeled property graph, vectors and text search |

For each system ask: what is expressible, what can be inferred, how is conflict and incompleteness handled, how are facts validated and exchanged, how do actions and security work? Platform-specific claims may change.

## 8. Practical experiment

See [reasoner.py](reasoner.py) and [test_reasoner.py](test_reasoner.py). The experiment implements the learner's traversal idea, including visited nodes, multiple asserted classes and disjointness checks, plus a small three-valued eligibility example.

From this directory, with Python 3.10+:

```sh
python -m unittest -v test_reasoner
```

This is a teaching implementation, not a general DL/OWL reasoner or a production action engine. A conflict-free result only means no supported contradiction is detected. No real data or carrier integration is used.

## 9. Revision questions

1. Why does subclass inference travel upward but not necessarily downward?
2. How does multiple inheritance change the algorithm? Why track visited nodes?
3. Is every cyclic hierarchy logically inconsistent?
4. Why is a mutex insufficient for class disjointness?
5. Why check inferred as well as asserted memberships?
6. Distinguish necessary, sufficient and equivalent definitions.
7. Why is unknown not false? When is absence meaningful?
8. Can one invoice satisfy both existential and universal shipment restrictions? What about known zero shipments?
9. Distinguish RDF, Turtle, RDFS, OWL, SHACL, SPARQL and a triple store.
10. Why is an ontology-driven system not necessarily an RDF/OWL system?
11. How would a workflow graph and an ontology model complement each other?

## 10. Next: practical ontology engineering

Use a synthetic FedEx-style invoice auditing vertical slice (one carrier, one fictional customer). Begin with competency questions and scope, model invoice, shipment, charge, contract and discrepancy, then connect source data through mappings. Add actual RDF/OWL artifacts and SHACL/inference/query tests, reusable auditing logic, and eventually simulated claim actions with explicit policies. Keep the existing workflow concept separate from semantic relationships. Prefer a standards-backed abstraction only after we have validated a working case. No proprietary rates or customer data.

## References

- [RDF Primer](https://www.w3.org/TR/rdf11-primer/)
- [RDF Schema](https://www.w3.org/TR/rdf-schema/)
- [Turtle](https://www.w3.org/TR/turtle/)
- [OWL 2 Primer](https://www.w3.org/TR/owl2-primer/)
- [SHACL](https://www.w3.org/TR/shacl/)
- [SPARQL](https://www.w3.org/TR/sparql11-query/)
- [Palantir Ontology](https://www.palantir.com/docs/foundry/ontology/)
- [Databricks Unity Ontology](https://www.databricks.com/blog/introducing-unity-ontology-open-governed-context-layer-enterprise-ai)
- [OntoBricks](https://www.ontobricks.org/)
- [NVIDIA Auto Ontology](https://github.com/NVIDIA/auto-ontology)
- [Apache Ossie](https://github.com/apache/ossie)
- [Helix Foundry](https://github.com/HelixDB/helix-foundry)
