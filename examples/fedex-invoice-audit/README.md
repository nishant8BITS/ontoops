# Reference case — Contractual invoice auditing

**Synthetic educational fixture, not actual FedEx prices or Mello customer data.** One fictional customer, Demo Retail GmbH, one fictional FedEx-style carrier account. All dates, IDs, rates and business terms are invented. The files are inputs and reference answers, not a completed ontology or implementation.

## Business problem

A finance manager needs to check whether the carrier billed according to the agreed contract, identify discrepancies and explain each supported conclusion using source evidence. All invoice lines are denominated in EUR; no tax, discounts, credits, currency conversion or additional charge types in this fixture.

## Fragmented source inputs

- [invoice-lines.csv](invoice-lines.csv): carrier billing export; invoice number + line number identifies a source line.
- [shipments.csv](shipments.csv): independent fictional customer shipment system; parcel_id is the tracking reference for this account.
- [contract-rates.csv](contract-rates.csv): structured extracts of fictional Contract C-001, two rate card versions.
- Contract terms and calculation logic (below): explicit synthetic business knowledge, not assumed universal carrier rules.

For this fixture the account and carrier are constant, and matching tracking_no and parcel_id refers to the same shipment. Do not generalize this scoped identity assumption to production identifiers. Source rows retain their IDs for evidence.

## Contract C-001 — fictional terms

1. The dispatch date, not the invoice date, determines the applicable rate card. Validity intervals are start-inclusive and end-exclusive.
2. Select the corresponding service, destination zone and chargeable weight band from the applicable rate card. Boundary convention: weight > lower bound and <= upper bound; only positive weights up to 20 kg are covered.
3. Contractual fuel amount is 20% of expected transportation cost (term FUEL-01, applicable to both rate cards).
4. Expected amounts in EUR are calculated with exact decimal arithmetic and rounded to cents using half-up rounding. Discrepancy = billed minus expected, at line level. Positive means overcharge; negative means undercharge; zero means correct.
5. If mandatory evidence is missing or there is not exactly one applicable rate row, expected amounts and discrepancies are unknown. Do not extrapolate or classify them as correct. Fuel depends on the expected transportation amount.
6. This exercise assumes the invoice lines are complete for the selected invoices. It does not imply completeness of other facts or invoice periods.

## Competency questions and ground truth

Scope: both supplied invoices, invoice dates in December 2026; aggregate positive verified line differences, same currency. This is a fixed educational answer key, not agent input in held-out evaluation runs.

| Invoice / tracking reference | Transport billed / expected | Fuel billed / expected | Verified overcharge |
|---|---:|---:|---:|
| INV-001 / TRK-001 | 120 / 100 | 24 / 20 | 24 |
| INV-001 / TRK-002 | 80 / 80 | 16 / 16 | 0 |
| INV-002 / TRK-003 | 110 / 110 | 22 / 22 | 0 |
| INV-002 / TRK-004 | 80 / unknown | 16 / unknown | unknown |

- CQ-01: confirmed overcharge EUR 24; total final overcharge remains unknown until TRK-004 is resolved. Total billed EUR 468; billed on auditable lines EUR 372; expected on auditable lines EUR 348; EUR 96 billed remains unauditable. Six of eight lines are auditable.
- CQ-02: INV-001, TRK-001, lines 1 and 2 have verified discrepancies. INV-002, TRK-004, lines 3 and 4 need evidence (not confirmed overcharges).
- CQ-03: TRK-001 transport EUR 20 above RN-02; fuel EUR 4 above FUEL-01 applied to expected transport EUR 100. Actual fuel is consistent with 20% of billed EUR 120, suggesting a computational dependency; the billing system's actual cause is not independently established.
- CQ-04: INV-001 expected total EUR 216 versus EUR 240 billed. TRK-003 expected EUR 132; RC-DEC/RD-02 applies due to December dispatch. INV-002 expected total unknown, not EUR 132. November-dispatched shipments use RC-NOV even though invoiced in December.
- CQ-05: cite invoice/line IDs, shipment rows, contract ID, applicable rate card and rate row ID, FUEL-01, calculation inputs and rule version. For unknown cases, identify the missing weight, not a fabricated estimate.

## How this case carries through the learning plan

Chapter 3: scope and competency questions; knowledge acquisition from these sources; conceptual model; formal axioms; source mappings and identity; queryable graph; inference, validation and queries; evidence lineage and rate-card history.

Chapter 4: define reusable read-only CalculateExpectedCharge, AuditInvoice, ExplainDiscrepancy and CheckEvidence capabilities; explicitly distinguish unknown from false. Model optional simulated claim eligibility/action contracts later. No actual carrier submission, policies or action runtime are implied by these input files; define those in Chapter 4.

Chapter 5: expose evidence-backed capabilities through MCP for existing compatible agents. Chapter 6: compare the same agent with raw sources vs semantic context; keep ground truth separate from agent-accessible inputs in evaluations.

## Deliberate simplifications and extension points

No dimensional weight calculation, multi-currency, VAT, discounts, tracking reuse, real contract exceptions or credit notes. Add fixtures only when a lesson needs them, including conflicting evidence, independent surcharge errors, duplicate invoices and historical corrections. The first fixture is small enough to verify manually, not a representative production benchmark.
