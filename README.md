# OntoOps

## Vision

**We don't build the intelligence. We build the business understanding that intelligence operates on.**

## Mission

OntoOps is a semantic infrastructure layer that transforms fragmented business knowledge into a unified, queryable and machine-interpretable environment for AI agents.

OntoOps is an experimental open-source learning and research project. Ontology is our starting point; semantic infrastructure is what we aspire to build. Existing agents can be both producers and consumers of business knowledge; OntoOps investigates the infrastructure they operate on, not a new foundation model or general-purpose agent runtime.

## Scope

- Integrate fragmented business knowledge from data, documents, code, business rules and recorded decisions.
- Model meaning, identity, relationships, time, provenance and uncertainty; expose existing deterministic business capabilities without rewriting every calculation into an ontology.
- Provide governed access through MCP, with API/SDK interfaces where useful. Keep the semantic core independent of the access protocol and model provider.
- Start with read-only question answering over one synthetic invoice-auditing domain. Explore governed actions only as a later experiment.

We do not aim to build a foundation model, general-purpose agent runtime or planning framework. No particular semantic language, graph store or implementation is mandatory.

## Learning approach

Problem → first principles → history → formal semantics → implementation → experiments → application → teach-back.

We start with a synthetic enterprise spend example and extract reusable abstractions only when justified by working examples.

## Research direction

[Research question 01 — What is the architecture of an agent-native business?](research/01-agent-native-business-architecture.md)

What is the minimum semantic infrastructure required to enable intelligent agents to understand and reason about a business reliably? We investigate ontology as one candidate component, not a predetermined answer, and compare representations using the same existing agent, tasks and underlying evidence. Governed operational capabilities are a later extension.

[Research question 02 — The business knowledge lifecycle in an agent-native enterprise](research/02-business-knowledge-lifecycle.md)

How can humans and agents collaboratively acquire, reconcile, verify, maintain and utilize evolving business understanding? We investigate interactive knowledge acquisition, tacit knowledge, clarification, evidence, decisions and the relationship between explicit business understanding and executable behavior, without prejudging the right abstractions.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for the curriculum and engineering milestones.

## Design principles

- Unify business meaning without requiring unified physical storage; reconcile representations, identities, time and authority as well as storage formats.
- Distinguish ontology definitions, instance knowledge, mappings and action execution.
- Keep deterministic business logic and authorization outside the LLM.
- Make decisions traceable to evidence and policies.
- Test competency questions, inference and operational behavior.
- Use synthetic data and simulated external actions.
- Remain agent-agnostic and evidence-driven; require explicit authority and escalation for any simulated external action.

## Status

- [Chapter 1 — The anatomy of an ontology](learning/02-conceptual-modeling/01-anatomy-of-an-ontology.md): conceptual foundations covered.
- [Chapter 2 — Formal semantics and reasoning](learning/03-formal-semantics/01-formal-semantics-and-reasoning.md): concepts covered and educational Python reasoning tests passed.
- [Chapter 3 — Practical ontology engineering and knowledge graphs](learning/04-practical-ontology-engineering/00-outline.md): theory covered; [learning notes](learning/04-practical-ontology-engineering/01-learning-notes.md) consolidated. [Practical implementation](learning/04-practical-ontology-engineering/02-implementation-plan.md) begins with a heterogeneous synthetic source fixture.
- [Chapter 4 — Operational ontology and governed capabilities](learning/05-operational-ontology/00-outline.md): planned; follow after Chapter 3 prerequisites.

The Chapter 3 implementation milestones (including the candidate RDF/OWL/SHACL experiment) remain open. No production runtime or autonomous execution capabilities have been implemented yet.
