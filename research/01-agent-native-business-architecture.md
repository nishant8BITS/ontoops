# Research question 01 — What is the architecture of an agent-native business?

**Recorded:** 19 December 2026  
**Status:** Open research hypothesis, not an established conclusion.  
**Context:** OntoOps Chapters 1–2 completed conceptually; revisit throughout the practical chapters.

## Refined project vision and boundary

**Vision:** We don't build the intelligence. We build the business understanding that intelligence operates on.

**Mission:** OntoOps is a semantic infrastructure layer that transforms fragmented business knowledge into a unified, queryable and machine-interpretable environment for AI agents.

The central project deliverable is the semantic environment, not the agent. Ontology is foundational domain meaning; semantic infrastructure additionally includes source mappings, facts, reasoning, validation, provenance, historical decisions and discoverable business capabilities. Existing frontier models and agent clients consume this environment, initially through a read-only MCP server; they may also assist with the acquisition and reviewed evolution of business knowledge. MCP is an access mechanism, not the semantic model itself. Keep API/SDK and alternative representations possible.

Graphify (codebase knowledge) is a useful conceptual analogy: OntoOps investigates business meaning across databases, documents, executable logic and recorded decisions. See [Graphify](https://github.com/Graphify-Labs/graphify). A decision record captures what was decided, the evidence available, governing policy and recorded justification or outcome; it does not invent an unrecorded rationale or substitute for future decision-making.

The immediate research question is: **What is the minimum semantic infrastructure required to enable intelligent agents to understand and reason about a business reliably?** The broader agent-native architecture question below remains open. Use existing agent clients and compatible models rather than building a general-purpose planner or orchestration framework. Operational capabilities can be exposed later with explicit authority; they are not prerequisites for useful read-only question answering.

## The motivation

Traditional enterprise software maps real-world entities, relationships, rules and processes into code, schemas, databases, documents and workflows. Much of the knowledge needed to operate the enterprise nevertheless remains distributed across applications, departments, people, conversations and institutional practices.

Humans have historically supplied much of the missing integration: discovering context, interpreting information, resolving ambiguities, negotiating trade-offs, coordinating across departments and taking responsibility for decisions. Software already automates many of these activities, but it does not necessarily expose a unified representation of the decision context.

As AI agents increasingly participate in both software development and business operations, we should question whether merely letting agents operate human-oriented software is sufficient. Agentic coding changes how software is produced; agentic operations change how it is used. Neither implies that existing storage technologies or deterministic programming should disappear.

## Chapter 3 design insight — fragmentation beyond storage

Enterprise knowledge is fragmented not only across storage systems, but also across representations, meanings, identities, time and authority. The ontology provides shared semantics; semantic infrastructure must connect evidence and reconcile the fragments, while exposing unresolved uncertainty.

We will test this insight by retaining the clean CSV reference case as a control and creating a synthetic heterogeneous variant: PDF contract, Excel rate cards, shipment CSV and relational billing data. Preserve underlying business facts initially, then introduce distinct conflict and temporal correction scenarios. A hybrid virtual/materialized architecture is a candidate, not an established result. Normalizing every source into one database is not assumed to be necessary or cost-free.

See the [Chapter 3 practical implementation plan](../learning/04-practical-ontology-engineering/02-implementation-plan.md).

## Related research — the business knowledge lifecycle

Our follow-up discussion investigates how the semantic environment is constructed and maintained, not only how agents consume it. Business understanding can remain implicit in human expertise, communications and executable artifacts; acquiring it may require eliciting clarifications and recording authorized decisions, not simply parsing documents.

See [Research question 02 — The business knowledge lifecycle in an agent-native enterprise](02-business-knowledge-lifecycle.md) for the refined hypotheses, candidate knowledge dimensions, interactive lifecycle and comparative experiments. The inquiry remains open to new abstractions as well as existing technologies; the existing decision-engine implementation is an example of the problem, not an architectural requirement.

## Central research question

> What is the minimum set of abstractions required to represent a business in such a way that AI agents can understand it, reason about it, act within it and improve their performance over time?

A related question: **Is ontology the fundamental answer, or one component of a deeper architecture for coordinated, goal-directed action under incomplete knowledge?**

We treat ontology as a hypothesis to investigate, not a conclusion or a mandatory technology choice.

## Working hypotheses

- Explicit domain semantics may help agents resolve ambiguity, connect information across systems, and reuse knowledge.
- A semantic model alone does not determine the best action, establish authority, or guarantee a successful outcome.
- Operational descriptions of actions, prerequisites, effects and policies may enable more reliable decisions and execution than unconstrained tool access.
- Goals, causal or predictive models, institutional and human context, decision provenance, durable execution and feedback may be necessary in addition to an ontology.
- The value of formal semantics is likely task-dependent. A well-designed API, SQL schema, metadata catalog or deterministic workflow may be sufficient for many bounded problems.
- A useful abstraction should hide unnecessary complexity without losing important guarantees. RDF/OWL are candidate technologies, not prerequisites; their adoption must earn its place through experiments.

## Candidate architectural concerns

| Fundamental question | Candidate abstraction |
|---|---|
| What exists and what does it mean? | Domain semantics, ontology, identity and relationships |
| What is happening, and how do we know? | World state, evidence, uncertainty, temporal context and provenance |
| What are we trying to achieve? | Goals, priorities, costs and competing objectives |
| What might happen if we intervene? | Causal or predictive models, simulation and uncertainty |
| What can we do? | Actions, capabilities, preconditions, effects and tool contracts |
| What are we permitted to do? | Policies, authorization, accountability and escalation |
| What actually happened? | Execution records, events, reconciliation and failure recovery |
| What can improve over time? | Decision memory, evaluations, feedback and reviewed adaptations |

These are candidate responsibilities, not a prescribed technology stack. A system can implement several of them together. Ontology may describe many of these concepts, but describing them is different from providing the algorithms, execution guarantees or institutional authority that make them useful.

A possible control loop:

```mermaid
flowchart TD
    G[Human-defined objectives and policies] --> D[Assess state and evidence]
    D --> P[Evaluate options and consequences]
    P --> A[Authorize selected action]
    A --> E[Execute and reconcile]
    E --> O[Observe outcomes]
    O --> D
    O --> L[Evaluate and propose improvements]
    L --> R[Review and version changes]
    R --> D
    S[Shared semantic model and capabilities] --> D
    S --> P
    S --> A
```

This is a conceptual architecture, not an implemented runtime. Keep decision logic, authorization and external effects separately testable and auditable.

## Reference case: one synthetic carrier invoice auditing workflow

Use one fictional customer and a FedEx-style carrier invoice workflow. All records, contracts, rates, claims and external responses are synthetic. Do not copy production data or proprietary business logic.

An illustrative objective: maximize net recovery while respecting deadlines, costs, authority and supplier constraints.

An ontology can describe how an invoice, shipment, charge, contract, discrepancy and claim relate. It cannot alone answer whether pursuing a EUR 5 overcharge is worthwhile. The decision may depend on processing costs, batching, likelihood of recovery, deadlines, applicable policy and competing priorities. A controlled simulation can make those trade-offs explicit without pretending that estimated outcomes are certain.

## Proposed comparative experiments

First evaluate read-only invoice auditing and business question answering. Compare ordinary schema/API tools over MCP with semantic tools over the same protocol where practical to isolate semantic benefit from protocol or interface quality. Hold the agent model, tasks, evaluation fixtures, external simulator and mandatory safety enforcement as constant as practicable; vary the information and abstractions presented to the agent. Include a deterministic workflow baseline to avoid assuming an LLM is necessary. Use identical authoritative facts and policy rules where applicable, distinguishing access from representation.

| Variant | What changes | Research question |
|---|---|---|
| A: Conventional baseline | Deterministic workflow and an agent with ordinary schema/API/tool access, evaluated separately | How far can existing software take us? |
| B: Semantic context | Add shared business concepts, relationships and mappings | Does explicit context improve the agent's accuracy or efficiency? |
| C: Operational context | Add modeled capabilities, action preconditions/effects and contextual policy metadata; keep enforcement constant | Does discoverable operational knowledge improve action selection, reduce invalid attempts and improve explanations? |
| D: Goals and feedback | Add explicit trade-off model, decision records and controlled feedback | Does it improve net recovery and adaptation on held-out scenarios? |

Where practical, compare a lightweight typed metadata model against a standards-based RDF/OWL model with equivalent supported knowledge. Separate the benefit of formal inference from the benefit of better documentation, retrieval or tool schema design. Compare variants with and without inference and report extra engineering and runtime cost. Do not release ungoverned variants against real systems.

### Evaluation criteria

- Correctness of audit findings, classifications and eligibility decisions.
- Completeness and accuracy of evidence and decision explanations.
- Rate of false positives, missed discrepancies and invalid action attempts.
- Unauthorized or duplicate effects: target zero in the simulator; do not treat a finite passing test suite as proof of safety.
- Correct abstention and escalation on unknown, conflicting or stale information.
- Simulated net recovery, accounting for processing costs and explicit risk assumptions, not gross recovery alone.
- Human intervention burden, latency, token/tool usage and maintenance effort.
- Performance on unseen scenarios, new contract terms and changed policy versions.

Include missing evidence, contradictory assertions, changed rates, expired deadlines, ambiguous identity, duplicate requests, simulated API failure and policy changes. Record expected outcomes and reasons before running the comparisons. Version the fixtures and keep development cases separate from held-out evaluations. Do not claim causal benefit from uncontrolled comparisons.

## Agent-assisted ontology evolution

Agents may propose new classes, relationships, mappings or rules when encountering previously unseen business situations. A proposal is not truth. Evidence, competency questions, impact analysis, regression tests, domain-expert approval, versioning and rollback remain important.

Agents must not grant themselves authority, silently change policy, or rewrite historical decisions. Preserve the knowledge and policy versions under which decisions were made.

Potential experiments: identify a modeling gap from a failed competency question; draft a change; compare pre/post behavior; review the change; and test against retained historical cases.

## What would challenge our hypotheses?

- A conventional baseline performs equally well or better for matched tasks and budgets.
- The ontology improves retrieval but not decision quality or operational outcomes.
- The overhead of mapping and maintaining formal semantics exceeds measurable benefits.
- A simpler typed capability and policy model provides comparable guarantees.
- Feedback improves performance on training cases but degrades held-out cases.
- A richer semantic model increases apparent confidence without improving grounded correctness.

Negative results are useful. Develop new or generic abstractions when evidence warrants it; do not constrain the inquiry to existing implementation paradigms.

## Relationship to the learning roadmap

Continue Chapter 3 (practical ontology engineering and knowledge graphs) using the scoped invoice auditing case. Use established techniques as experimental candidates, but investigate their assumptions and consider new abstractions when concrete evidence warrants them. Build incremental, testable capabilities in later chapters: semantic integration, discoverable business functions and governed actions, MCP access for existing agents, and comparative evaluations. Any bounded autonomy experiment is secondary and uses external agent clients or a small test harness, not a new general agent framework. Revisit this research question at each milestone with evidence, limitations and revised hypotheses.

The aim is not to replicate any vendor platform, or to assume every business can or should be fully automated. It is to investigate which abstractions enable humans and machines to collaboratively understand, operate and improve a business.

## Open questions

- Where should the boundary between semantic knowledge, operational logic, goals and policy lie?
- When is formal entailment more valuable than probabilistic retrieval or conventional SQL?
- What is the right balance between declarative domain knowledge and executable code?
- How can models represent social commitments, uncertainty, tacit knowledge and competing objectives?
- How should agents propose semantic changes without undermining shared meaning and accountability?
- How do we measure improvement in decision quality rather than the sophistication of the architecture?
