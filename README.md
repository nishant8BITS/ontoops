# OntoOps

**From first principles of ontology to reliable autonomous systems.**

OntoOps is an experimental open-source learning project exploring domain semantics, knowledge graphs, business logic and governed actions as foundations for agentic AI.

## Learning approach

Problem → first principles → history → formal semantics → implementation → experiments → application → teach-back.

We start with a synthetic enterprise spend example and extract reusable abstractions only when justified by working examples.

## Research direction

[Research question 01 — What is the architecture of an agent-native business?](research/01-agent-native-business-architecture.md)

What is the minimum set of abstractions that lets AI agents understand a business, reason about it, act within it and improve over time? We investigate ontology as one candidate component, not a predetermined answer. Compare formal semantics and operational models against simpler baselines using the synthetic invoice auditing case.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for the curriculum and engineering milestones.

## Design principles

- Separate semantics from physical storage.
- Distinguish ontology definitions, instance knowledge, mappings and action execution.
- Keep deterministic business logic and authorization outside the LLM.
- Make decisions traceable to evidence and policies.
- Test competency questions, inference and operational behavior.
- Use synthetic data and simulated external actions.
- Prefer bounded autonomy with explicit escalation and stopping conditions.

## Status

- [Chapter 1 — The anatomy of an ontology](learning/02-conceptual-modeling/01-anatomy-of-an-ontology.md): conceptual foundations covered.
- [Chapter 2 — Formal semantics and reasoning](learning/03-formal-semantics/01-formal-semantics-and-reasoning.md): concepts covered and educational Python reasoning tests passed.
- Chapter 3 — Practical ontology engineering and knowledge graphs: next; one synthetic FedEx-style invoice auditing vertical slice.

The formal RDF/OWL/SHACL implementation milestones remain open. No production runtime or autonomous execution capabilities have been implemented yet.
