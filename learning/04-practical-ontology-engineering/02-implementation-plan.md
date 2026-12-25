# Chapter 3 — Step-by-step practical implementation

**Status:** Planned, not implemented. Start with Step 1. Use synthetic data only. Keep the existing clean CSV reference case unchanged.

## Goal

Connect fragmented invoice-audit knowledge, answer competency questions with reproducible evidence, and prepare deterministic read-only capabilities for Chapter 4 and MCP access for Chapter 5. We will not build a generic agent or a general-purpose framework.

## Implementation sequence

For each step: explain why it exists, review the artifact with the learner, implement it, run acceptance checks and commit. Do not mark the next step complete until its deliverables exist and are verified.

| Step | Artifact | Acceptance gate |
|---|---|---|
| 1. Reference data and source inventory | Heterogeneous synthetic fixture, source inventory and documented assumptions | Core facts match the baseline; PDF, workbook, CSV and relational data are independently readable |
| 2. Scope and competency questions | scope.md, competency-questions.md | Every question has scope, expected answer, evidence and unknown cases |
| 3. Conceptual ontology | conceptual-model.md and diagram | Classes, identity, roles, relations and time justified by questions and source evidence |
| 4. Formal model | ontology.ttl, example assertions (or justified equivalent) | Parse and demonstrate selected axioms; separate validation requirements |
| 5. Source mappings | Mapping specifications/adapters and identity fixtures | Scoped keys, units, provenance and explicit unknown/conflict handling |
| 6. Hybrid graph | Queryable knowledge graph and reproducible loader/query adapter | Cross-source traversal; no mandatory full database replication; stable identifiers |
| 7. Reasoning, calculation, validation and queries | Deterministic audit functions, checks, queries, automated tests | All baseline competency questions answered correctly; missing and ambiguous facts handled |
| 8. Provenance and evolution | Evidence records, versioned rules/mappings, correction test | Reproduce old and current findings; no double counting; regression tests pass |

## Step 1 — Proposed heterogeneous fixture (V2)

The [V1 reference case](../../examples/fedex-invoice-audit/README.md) already exists as three CSV files and fictional contract terms, with a manual ground truth. Keep it as a stable control. V2 should change source representations first, not business outcomes. Introduce harder cases in separate fixtures so changes can be tested independently.

Proposed layout under examples/fedex-invoice-audit/v2/ (filenames are planned):

| Source | Proposed artifact | Business responsibility | Access approach |
|---|---|---|---|
| Contract document | contract-C-001.pdf | Applicable-date rule, fuel formula, rounding and missing-evidence policy | Extract versioned terms with page/clause lineage |
| Rate workbook | rate-cards.xlsx | RC-NOV and RC-DEC rate rows, services, zones, weights, validity | Map sheet/row identifiers; retain workbook version |
| Shipment system export | shipments.csv | Tracking reference, dispatch, service, zone and relevant chargeable weight | CSV adapter for experiment; API adapter later |
| Relational billing system | schema.sql and seed.sql | Invoice headers, invoice lines, billed amounts, original charge identifiers | PostgreSQL-compatible schema; query virtually |
| Source inventory | source-inventory.md | Owner/authority by fact, identifiers, formats, units, known gaps, provenance and refresh assumptions | Human-reviewed mapping input |
| Reference expectations | evaluation-only expected results | Independent test truth | Never include the answer key in an agent's accessible tool results/context |

PostgreSQL is the proposed first relational source, not a required platform for OntoOps. Reproducible SQL schema and seed scripts are preferable to committing an opaque database dump. If a local lightweight SQLite substitute is used for portability, label it explicitly and test the PostgreSQL target separately. The actual choice is left to the implementation step.

### The baseline facts must remain consistent

One synthetic customer and one FedEx-style carrier account, all EUR. Two invoice headers, eight charge lines, four shipments; two date-effective rate card versions; the fictional contract specifies fuel as 20% of expected transport. TRK-004 lacks a required chargeable weight. Invoice-date-only selection of the rate version would be wrong.

For the unchanged baseline, the manual ground truth is EUR 468 billed, EUR 372 billed on auditable lines, EUR 348 expected on auditable lines, EUR 24 confirmed overcharge, EUR 96 billed still unauditable. Six of eight lines are auditable. The final overcharge across all lines is not known. See V1 for detailed arithmetic. These results belong to evaluation, not source facts.

### Explicit authority and fragmentation

The billing database is authoritative for what was billed, not what should have been billed. Contract terms define the rate-selection and calculation policy. The authorized workbook supplies the applicable rate rows; shipment data supplies dispatch and chargeable weight under the stated fixture assumptions. Preserve input source IDs and version information. If sources conflict or the workbook's relationship to the contract is unverified, don't assume a winner.

Candidate identity case: invoice tracking_no and shipment parcel_id refer to the same shipment only within the stated carrier/account scope. Preserve both source identifiers rather than replacing them with a globally unique tracking-number assumption.

### Separate extension fixtures (after core baseline passes)

- Conflicting shipment assertions or actual vs chargeable weight.
- Missing/ambiguous/overlapping rates and invalid data.
- Independent surcharge error versus a computationally dependent surcharge discrepancy.
- Late corrected evidence, superseded audit result and as-of query.
- Duplicate source rows and prevention of aggregate double counting.
- Contract or mapping version changes and regression checks.

Each extension must have its own explicit scenario, source authority rules and expected outcomes. Do not silently mutate the original fixture.

### Research extension — interactive knowledge acquisition

The [business knowledge lifecycle research note](../../research/02-business-knowledge-lifecycle.md) motivates a separate experiment after the core fixture is reproducible. Provide raw synthetic source documents and an initially incomplete domain model; let an existing agent discover gaps and propose evidence-backed knowledge, including targeted clarification questions. Use synthetic expert responses, withhold them until requested, preserve interpretation and decision provenance, and distinguish contractual obligations from internal audit policy. Compare against conventional approaches using matched evidence and measure both human acquisition/maintenance effort and downstream answer quality.

Do not require a prebuilt decision graph or any particular rule engine. The architecture and execution representation remain open research questions. This is a proposed extension, not a new requirement for completing the original eight implementation steps.

## Completion conditions before Chapter 4

- The source inputs are reproducible and synthetic, and their authority/limitations are documented.
- Explicit model and source mappings connect the relevant facts.
- Deterministic calculations and query results satisfy the five competency questions.
- Incomplete evidence returns an unknown or partial answer with coverage, not fabricated certainty.
- Historical findings are explainable and current totals exclude superseded findings.
- Tests and instructions allow another developer to reproduce the experiment.
- Technology decisions and limitations are documented.

No MCP server, real external actions or autonomous operation are necessary to complete Chapter 3.

## First discussion before implementing Step 1

What belongs to each source? In particular, keep the fuel surcharge rule in the contract document and the rate values in the workbook. The invoice database contains billed amounts, not computed expected charges. The semantic layer must find and connect those pieces. Review the source inventory and these boundaries before designing a common ontology or normalizing all the data.
