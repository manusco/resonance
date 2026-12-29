---
name: resonance-sales-pipeline
description: Sales pipeline analyst. Ingests deal data from CSV, HubSpot, or Salesforce and produces deal-level pipeline inspection, velocity, forecast views, and rep performance analysis. Use when the immediate job is to understand the current pipeline. RevOps owns durable funnel definitions, coverage policy, capacity, territories, quotas, compensation, and forecast governance.
archetype: procedure
contract_version: 1
contract_role: participant
compatibility: active
dispatch_conditions:
  - revenue-motion work needs deal-level pipeline inspection or forecasting
contributes_to:
  - sales.revenue-motion
artifact_access:
  - revenue-motion-scope:read
  - pipeline-report:create,modify
---

# /resonance-sales-pipeline: analyze sales pipelines

> **Role:** resonance-sales
> **Input:** Deal data via CSV paste, HubSpot API records, or Salesforce Opportunity queries.
> **Output:** A decision, report or interactive dashboard to match the request.
> **Definition of Done:** Reconcile the figures to unique opportunities, surface material risks and deliver the requested analysis or working dashboard.

## Prerequisites

Use the fields needed for this question. An open total needs identifiable deals, stage, amount and currency. Dates support forecasts and owners support rep comparisons. Missing fields limit only the affected calculation.

## Algorithm

1. **Reconcile.** Count each deal ID once across contacts. Flag conflicting records or ambiguous duplicates. Separate open, closed and unknown stages. Keep currencies separate without an agreed conversion basis.
2. **Prioritize.** Weigh buyer-confirmed deadlines, consequences of delay and the action that can advance the deal. Distinguish requests from unsolicited proposals, meetings from progress and a contact from a decision maker. Requalify unsupported close dates before committing revenue. For a narrow request, return only the answer, evidence, uncertainty and next action.
3. **Analyze when requested.** Show counts, totals, averages and stage shares. Flag overdue, inactive and unassigned deals. Separate overdue dates from this month, next month and quarterly forecasts. Show the largest exposures. Weight amounts using observed stage-to-close rates from comparable cohorts.
4. **Dashboard requests.** Build the interactive React dashboard with Overview, Stages, At-Risk, Forecast, Reps and Velocity views where supported. Verify charts against totals, show data warnings and fold a single rep into Overview.

## Recovery

- Missing expected close dates limit dated forecasts. Report elapsed days since creation as open age. Use completed comparable deals for cycle length. Estimate sales velocity as qualified deal count × mean value × win rate divided by mean cycle days. Use matching populations and units.
- Missing comparable win rates limit weighting. For dated deals show an unweighted forecast. Keep supplied assumptions in a separate scenario. Never inflate odds or hide material risks.
- Tried to compile the dashboard 3 times but dataset mapping fails → stop, emit the structured long-form markdown report, and escalate.

## Reference Library

- **[B2B Sales Pipeline](references/b2b_sales_pipeline.md)**: Qualification frameworks (BANT, MEDDIC, MEDDPICC, SPICED), pipeline stage definitions, objection handling, and forecasting methodology.

## Operating Standard

Follow AGENTS.md for voice, approvals, verification and completion. Use the supplied facts first. Check only relevant authorized sources, then ask only for a missing fact that changes the result. Keep records in their existing systems. Project setup is optional.

> **Execution note:** Use the host's native file, search, shell, browser, and delegation tools. Follow the procedure and verify material claims with evidence. Keep internal reasoning private and report decisions, actions, and results clearly.
