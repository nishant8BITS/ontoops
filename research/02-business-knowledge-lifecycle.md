# Research question 02 — The business knowledge lifecycle in an agent-native enterprise

**Recorded:** 25 December 2026  
**Status:** Research discussion and working hypotheses; not a validated architecture or implementation decision.  
**Related:** [Research question 01 — Agent-native business architecture](01-agent-native-business-architecture.md) · [Chapter 3 practical implementation plan](../learning/04-practical-ontology-engineering/02-implementation-plan.md)

## 1. Starting point: learn from the problem, not the available technologies

OntoOps preserves its guiding vision:

> We don't build the intelligence. We build the business understanding that intelligence operates on.

And its mission:

> OntoOps is a semantic infrastructure layer that transforms fragmented business knowledge into a unified, queryable and machine-interpretable environment for AI agents.

The discussion extends our focus from making existing knowledge available to agents to investigating how humans and agents collaboratively acquire, construct, reconcile, verify, maintain and utilize business knowledge.

Existing technologies are resources for the investigation, not its boundaries. Avoid reinventing something merely for novelty, but do not rule out new abstractions, representations, languages or execution mechanisms because a related technology already exists. If an existing abstraction fails to preserve or express essential business semantics, understand why and consider alternatives. Seek evidence, including evidence against our hypotheses.

We have not established that no comparable infrastructure exists. The claim that available tools leave important gaps is a motivation to investigate, not a completed market or literature review.

## 2. Motivation from real enterprise work

A recurring workflow in transportation invoice auditing illustrates the problem. An operations specialist interprets contracts, amendments and rate cards, asks the customer to clarify ambiguous terms, and translates the acquired understanding into executable audit conditions, decision tables and calculation functions.

The specialist confirms that, in practice, the knowledge behind the resulting implementation can remain distributed among emails, team messages, decision graphs, informal documentation and the memory of the person who implemented it.

This observation is recorded at a generalized level. No customer documents, commercial rates, identifiers, private messages, production decision graphs or proprietary implementation details belong in this public repository. All concrete examples and experiments below are synthetic.

### Two distinct bottlenecks

1. **Human construction and maintenance:** humans repeatedly interpret sources, resolve gaps, map terminology and translate understanding into executable artifacts. Changing a rule can require rediscovering the original context.
2. **Agent comprehension:** a rule engine artifact can be syntactically machine-readable and executable without making all of its domain meaning, evidence, applicability and rationale explicit. An agent may need to reverse-engineer the implementation or ask the engineer for clarification.

The second issue is not that code or decision graphs are inherently unreadable. They can explicitly encode rich semantics and explanations. The question is whether the information needed for tasks other than their original execution remains accessible, accurate and reusable.

## 3. Business knowledge and its executable projections

A traditional workflow often looks like this:

```mermaid
flowchart TD
    S[Contracts, data, conversations, experience] --> H[Human interpretation and clarification]
    H --> E[Executable logic, decision tables, workflows]
    E --> O[Business outcomes]
    H -. context retained elsewhere .-> F[Emails, messages, documentation, personal memory]
```

A person makes interpretation decisions while transforming source knowledge into a specific implementation. That transformation may be lossy: the system preserves what is necessary to compute one outcome but may omit source authority, explanations, alternate interpretations, rejected options and historical context. The omitted context may still be recoverable from the original evidence; do not assume it is irretrievably lost.

A candidate paradigm is to make the explicit understanding of the business a first-class artifact and derive or connect multiple kinds of executable behavior from it.

```mermaid
flowchart TD
    S[Fragmented enterprise evidence] --> A[Agent-assisted acquisition and elicitation]
    H[Domain experts and authorized owners] <--> A
    A --> V[Reconciliation, verification, approval]
    V --> K[Versioned business understanding]
    K --> Q[Querying and agent reasoning]
    K --> E[Deterministic execution or generated artifacts]
    K --> M[Simulation and analytics]
    E --> O[Observed outcomes]
    O --> A
```

This is a research hypothesis, not a prescribed architecture. An executable artifact might be generated, interpreted directly, linked as a capability, or remain authoritative for what software actually does. Some algorithms may be best represented as code. Some rules may benefit from explicit declarative representations. Evaluate their trade-offs rather than mandating a rule engine, DSL, RDF/OWL, graph store, YAML schema or other implementation approach.

The existing decision graph is evidence of how the current business process is implemented, not a dependency, design constraint, or ground truth for a new system. The implementation of business logic is distinct from the authoritative business obligation it is intended to enforce.

### Domain specificity and abstractions

A domain model should express domain nuances; this is its purpose. The question is whether the underlying infrastructure can represent those nuances without hardcoding every domain, customer or contract into its core.

We should examine whether concepts such as entity, identity, relationship, rule, constraint, evidence, authority, time, event, interpretation, decision and capability provide reusable primitives, and what is missing. Do not assume this list is adequate, or invent an abstract universal framework before examining concrete cases. A generic representation that erases important differences is not an improvement over a domain-specific one.

## 4. Business knowledge is not simply waiting to be extracted

The discussion identified at least four different acquisition situations:

| Situation | Example | Appropriate responsibility |
|---|---|---|
| Explicit knowledge | A contract unambiguously specifies a rate | Extract and verify against source evidence |
| Implicit or tacit knowledge | An auditor knows how an unusual service code maps to a contractual product | Elicit knowledge from an appropriate expert; record its scope and authority |
| Ambiguous or conflicting knowledge | A pricing clause or amendment admits competing interpretations | Detect uncertainty, preserve alternatives, ask a targeted clarification question |
| Newly created knowledge | An authorized customer adopts a new internal exception-handling policy | Capture the actual decision, effective time, authority and rationale; review its effects |

These require different treatment. A candidate extracted fact is not automatically an accepted fact. An expert's answer is a scoped assertion, not necessarily a change to the agreement. An agent's inference or proposal is not an authorized decision. Some tacit expertise may not be fully articulable or recoverable; preserve unresolved gaps rather than fabricating explanations.

## 5. Dimensions of business understanding

| Dimension | Example in the reference domain |
|---|---|
| Declarative | An invoice line bills a transportation service |
| Semantic | What chargeable weight means and why it differs from measured weight |
| Procedural | How expected transportation cost is calculated |
| Conditional | When a surcharge applies and which exception takes precedence |
| Normative | What the contract obliges a carrier to charge and what an internal policy permits |
| Temporal | When a rate, interpretation or policy applies and when it became known |
| Causal | What actually led to a discrepancy, if supported by evidence |
| Epistemic | What supports an assertion, how certain it is, who can resolve a gap |
| Tacit | An experienced auditor's interpretation of an unfamiliar billing situation |
| Decision | What was decided, by whom, under what policy and evidence, and why if recorded |

These are useful perspectives, not an exhaustive taxonomy or a proposed universal schema. They can overlap. An ontology may represent some or many of them; the mechanisms for acquiring evidence, interpreting commitments, calculating results, controlling execution and resolving uncertainty may require additional abstractions.

## 6. A synthetic example: customer clarification is not the same as contract truth

Imagine a fictional contract specifies a charge of EUR 5 for a service. An audit specialist is told to handle a subset of invoices for billing account A differently.

Several possible meanings must be distinguished:

- An authorized amendment changes the agreed price.
- A customer offers an interpretation of an ambiguous term, pending confirmation.
- The customer adopts a different internal audit treatment or tolerance.
- An authorized decision waives recovery for a particular case without changing the contractual expected amount.

An implementation might encode each situation as a changed condition or numeric threshold. But they represent different business knowledge and require different authority, temporal scope and downstream behavior. Not every customer preference establishes a contractual obligation, and a waiver does not make an overcharge disappear from historical evidence.

Candidate representation responsibilities:

| Knowledge object | What to preserve |
|---|---|
| Contractual assertion | Source document and clause, subject, scope, validity and authorization |
| Interpretation | Interpreted assertion, alternatives, relevant evidence and review/confirmation status |
| Customer clarification | Question, actual answer or approved summary, respondent role, authority, time and evidence reference |
| Internal policy | Scope, criteria, effective version, approval and relation to contractual obligations |
| Decision record | Selected treatment, applicable policy, evidence, actor, time, outcome and recorded rationale |
| Implementation link | Which rule, function or generated artifact implements which accepted knowledge version |

These names are candidate concepts, not final classes or software APIs. Whether an implementation link is needed depends on the selected architecture.

## 7. Interactive acquisition and the knowledge lifecycle

Knowledge acquisition should be investigated as an iterative process rather than only a document ingestion pipeline.

1. Discover relevant sources and experts.
2. Build an initial, possibly incomplete representation of meaning.
3. Identify missing, conflicting, stale, ambiguous or unsupported assertions.
4. Ask targeted questions of appropriate humans or retrieve additional evidence.
5. Propose new knowledge or changes to the existing model, explicitly separating proposals from accepted assertions.
6. Verify, reconcile and obtain approval commensurate with the decision's significance and authority.
7. Expose a versioned semantic environment for querying, reasoning and appropriate execution.
8. Observe outcomes and detect new knowledge gaps.
9. Revisit and evolve the representation while preserving provenance and historical interpretation.

Agents can be both **knowledge producers** (acquire, elicit, reconcile, propose) and **knowledge consumers** (query, reason, explain and invoke capabilities). Existing frontier agents remain the intelligence providers; OntoOps investigates the infrastructure that supports their work. Humans shift from repeating all interpretation and configuration work to supplying domain knowledge, resolving uncertain or consequential questions and exercising governance. Human involvement is not eliminated by assumption.

An infrastructure for this lifecycle should be able to expose unresolved questions and their consequences. For example, an absent rate might prevent an expected-cost calculation but still allow retrieval of the billed amount. Knowing that information is missing is itself useful knowledge. Keep missing, explicitly false, conflicting, not applicable, unverified and not authorized separate.

### Candidate lifecycle information

Explore whether source assertions, evidence references, interpretations, clarification requests and answers, accepted knowledge versions, policies, decision records and implementation links are necessary first-class objects. Retain the identity and authority of relevant sources; distinguish valid time, knowledge time, policy version and implementation version. Preserve superseded assertions rather than silently overwriting historical understanding. Review scope and access controls before using enterprise messages or personal information.

## 8. Research questions

**Central question:**

> How can humans and AI agents collaboratively construct, maintain and utilize an evolving, machine-interpretable understanding of an enterprise?

Related questions:

- What information is lost or obscured when business understanding is translated directly into executable logic?
- What minimum semantic primitives can capture meaning across domains without erasing domain nuance?
- Can an agent acquire contractual knowledge from raw evidence, recognize its own gaps, ask useful questions and reliably incorporate answers?
- How should contractual knowledge, interpretation, internal policy, decisions and executable implementation relate?
- When is an explicit representation of procedural knowledge better than linking existing code? When do we need a new representation or execution mechanism?
- How can a system represent uncertainty, authority, disagreement and incomplete or tacit knowledge without pretending to know what it does not?
- Can a new auditor or agent discover why an earlier decision was made without depending on the original implementer?
- How can a system evolve business knowledge and ontology definitions without silently changing authority or historical conclusions?
- Does the additional semantic infrastructure reduce total human maintenance effort rather than moving the bottleneck from rule engineering to ontology engineering?

## 9. Proposed research method and falsifiable experiments

Keep the existing clean CSV reference case as the control. Build the heterogeneous fixture already planned in Chapter 3. Start with raw synthetic contracts, rate sheets, invoices and shipments, not a prebuilt decision graph as the required source of meaning.

Only after testing the base case, introduce separate synthetic scenarios where relevant knowledge is absent from the contract:
- an undefined service code requiring a scoped clarification;
- a conflicting amendment requiring authority and effective-date resolution;
- ambiguous wording that cannot be resolved from the provided material;
- an internal audit policy that does not alter the contractual obligation;
- a historical exception decision and subsequent supersession.

For a reproducible interactive experiment, prepare a minimal synthetic expert answer set with scoped authority and keep answers unavailable until the relevant clarification is requested. Keep independent expected outcomes out of the agent's inputs, and record them before running the experiment. Include an intentionally unanswerable question. A simulated expert is not evidence that real enterprise elicitation will work; later evaluate with consented domain experts and suitable data governance.

Compare alternative approaches under matched model, source evidence, allowed clarifications, budget, task and policy conditions where feasible:

| Variant | What to test |
|---|---|
| Raw-source baseline | Existing agent retrieves documents, structured data and permitted clarification answers directly |
| Implementation-oriented baseline | Agent translates equivalent evidence into a conventional decision representation with appropriate human review |
| Semantic environment | Agent proposes explicit facts, interpretations, relationships, rules and evidence links, then consumes the reviewed representation |
| Interactive semantic environment | Add explicit knowledge-gap identification, clarification records, versioning and approved updates |

Separate knowledge acquisition performance from knowledge utilization performance. A better extractor and a better representation are distinct interventions. Evaluate variants with equivalent information available at evaluation time and report the cost of obtaining it. A conventional system with good metadata and decision provenance may perform equally well; that would be an informative result.

Measures:
- Accuracy and coverage of extracted knowledge, mappings and applicable rules.
- Evidence grounding and fidelity to contractual terms, policies and actual decisions.
- Ability to detect and communicate uncertainty rather than invent a fact or policy.
- Quality and number of clarification questions, human review effort and total onboarding/maintenance time.
- Correctness of downstream audit calculations, explanations and coverage reporting.
- Reusability across new tasks, contracts and later consumers.
- Correct historical reconstruction after changes and avoidance of unauthorized modifications.
- Implementation complexity, latency, model/tool usage and cost.

Reject or revise the proposed abstraction if a simpler approach matches its benefits, if ontology maintenance shifts rather than reduces the human bottleneck, if knowledge cannot be captured reliably enough to support execution, or if the representation loses semantics that the original artifacts preserve.

## 10. Relationship to the learning roadmap

This note extends research question 01 rather than replacing it. Chapter 3 remains a bounded learning experiment with one synthetic invoice-auditing domain. Formal semantic technologies are candidates. The immediate objective remains a reproducible foundation and evidence-backed read-only answers; interactive acquisition can be tested as a separate extension. Chapter 4 and later chapters explore operational capabilities, MCP, and comparative evaluation as planned.

We are not committing to a particular execution engine, a new programming language, a universal ontology or a self-governing agent. We are also not ruling these out in principle merely because alternatives exist. The questions, evidence and experiments should determine what needs to be built. For now, keep the focus on understanding how business meaning is produced, lost, preserved and reused.

**Next investigation:** study more synthetic equivalents of real enterprise situations. For each, ask what the human knows, where it came from, what the implementation retains, what remains implicit, how it might be represented and how an agent could acquire or verify it. Use those observations to refine the model and design controlled experiments.
