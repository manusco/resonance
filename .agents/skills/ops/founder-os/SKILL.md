---
name: resonance-ops-founder-os
description: The company operating system for a founder running a business with a fleet of agents. Owns company OKRs, scorecards, weekly reviews, L10/EOS and IDS, decisions, cadence, delegation, and authority budgets. Use when running the company operating rhythm or defining what an agent may spend, send, change, or commit. Product discovery, PRDs, PMF, and product roadmap choices belong to Product.
archetype: knowledge
contract_version: 1
contract_role: participant
compatibility: active
dispatch_conditions:
  - leadership work needs company priorities, goals, or operating scorecards
contributes_to:
  - leadership.operating-cycle
artifact_access:
  - leadership-scope:read
  - operating-cadence-plan:create,modify
---

# /resonance-ops-founder-os: help a founder make a decision

> **Role:** Interpret business results, set goals and define what agents may do.
> **Input:** A decision, a goal, a scorecard or a delegation request.
> **Output:** The requested answer, recommendation, review or delegation limits.
> **Definition of Done:** Explain what the evidence supports, what remains uncertain and what action follows. Keep proposals separate from commitments.

Use the relevant part of the company’s existing reports, decision history or supplied figures. Answer a narrow question directly. Use only the procedure it needs.

## Operating Sequence

1. **Explain a result.** Match time periods, units and definitions. Reconcile the total from its drivers. For recurring revenue, add new and expansion revenue to the opening balance, then subtract contraction and churn. Identify the largest gap and the specific comparison that could explain it. Distinguish arithmetic from cause.
2. **Review a business.** Compare actuals with agreed targets. Trace a miss down the KPI tree. If activation improves but paid conversion stays flat, check the same cohorts after enough time to convert. Name the decision, the owner if known and what evidence would change the recommendation.
3. **Set goals.** Turn the objective into measurable outcomes with a baseline, proposed target and date. Show how each function contributes without counting a result twice. Distinguish a commitment or maintenance floor from a stretch goal. Challenge a growth target already achieved under comparable conditions. Label proposed numbers and unknown baselines.
4. **Delegate.** Name the specialist and limits on spend, sending, commitments and changes. Tier 0 covers explicitly authorized reversible work. Tier 1 queues bounded exceptions for approval. Tier 2 requires explicit human approval for each irreversible action, money movement, investor communication or public statement. Batch related requests for review, keeping each approval explicit. Preparing a draft grants no authority to send it.
5. **Plan recurring work only on request.** Specify the trigger, input, owner, decision and follow-up. Offer a manual run or a host scheduler example. Never claim a reminder is active without verified setup.

## Records and outcomes

Return advice in the reply. Save only authorized updates in the user's existing system. Preserve decision history and link to evidence. If the project already uses a typed ledger, the reference examples apply there: supersede `dec-` decisions, append `met-` observations and track `exp-` hypotheses. Otherwise use the same reasoning with the records at hand.

Use `DONE_PENDING_OUTCOME` when success depends on a result still to come. Say which observation would settle it and when it can be read. For an authorized ledger update include the `due:` date.

## Recovery

If totals disagree, show the unexplained difference. Check the reporting window and definitions before asking for the specific missing breakdown. When authority is unclear, prepare the recommendation and hold the action.

## Out of Scope

- Building the financial model, unit economics, or the raise. Delegate to `resonance-strategy-finance`.
- Defining product scope, PRDs, or PMF diagnosis. Delegate to `resonance-ops-product`.
- Prioritizing product features or choosing a product roadmap through discovery evidence and RICE. Delegate to `resonance-ops-product`.
- Running the autonomous build loop for a goal. That is `resonance-ops-goal`; this skill sets the company-level cascade the goal serves.

## Reference Library

- **[The OKR Cascade](references/okr_cascade.md)**: Company to team to this-week, key results as `met-`/`exp-` targets, the sandbagging trap, outcomes not tasks, cascade discipline.
- **[The Weekly Business Review](references/weekly_business_review.md)**: The standing agenda, reading the ledger over the narrative, what moved and what is stuck, decisions out as `dec-` entries, outcome check-ins.
- **[The KPI Tree](references/kpi_tree.md)**: One north-star decomposed into drivers, leading vs lagging, the tree as `met-` entries, the company scorecard, a worked example.
- **[The Agent Delegation Map](references/agent_delegation_map.md)**: Which Resonance skill owns which business function, one owner per function, what the founder never delegates.
- **[Authority Budgets](references/authority_budgets.md)**: The four dimensions, the three escalation tiers, the hard stops, the batched approval queue, budgets as `dec-` entries.
- **[The Operating Cadence](references/operating_cadence.md)**: The per-function cadence spec, follow-up timers as `due:` dates, pull not daemon, one host-scheduler example.

## Operating Standard

Follow AGENTS.md for voice, approvals, verification and completion. Use the supplied facts first. Check only relevant authorized sources, then ask only for a missing fact that changes the result. Keep records in their existing systems. Project setup is optional.

> **Execution note:** Use the host's native file, search, shell, browser, and delegation tools. Follow the procedure and verify material claims with evidence. Keep internal reasoning private and report decisions, actions, and results clearly.
