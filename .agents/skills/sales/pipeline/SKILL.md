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
2. **Answer the decision.** For a priority question, name the deal, evidence, risk and next action. For an open total, show confirmed value and unresolved rows. Stop there for a narrow request.
3. **Analyze when requested.** Show counts, totals, averages and stage shares. Flag overdue, inactive and unassigned deals. Separate overdue dates from this month, next month and quarterly forecasts. Show the largest exposures. Weight each amount by a comparable observed win rate.
4. **Dashboard requests.** Build the interactive React dashboard with Overview, Stages, At-Risk, Forecast, Reps and Velocity views where supported. Verify charts against totals, show data warnings and fold a single rep into Overview.

## Recovery

- Close dates are missing across dataset → skip the Forecast tab and calculate velocity using creation-to-present metrics.
- Probability values are missing → do not pretend a weighted forecast is measured. Use observed cohort conversion if available; otherwise show an unweighted forecast and a clearly labeled assumption scenario.
- Tried to compile the dashboard 3 times but dataset mapping fails → stop, emit the structured long-form markdown report, and escalate.

## Reference Library

- **[B2B Sales Pipeline](references/b2b_sales_pipeline.md)**: Qualification frameworks (BANT, MEDDIC, MEDDPICC, SPICED), pipeline stage definitions, objection handling, and forecasting methodology.

## Operating Standard

Follow AGENTS.md for voice, approvals, verification and completion. Use the supplied facts first. Check only relevant authorized sources, then ask only for a missing fact that changes the result. Keep records in their existing systems. Project setup is optional.

> **Execution note:** Use the host's native file, search, shell, browser, and delegation tools. Follow the procedure and verify material claims with evidence. Keep internal reasoning private and report decisions, actions, and results clearly.
