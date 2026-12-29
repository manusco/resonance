---
name: resonance-marketing-run-campaign
description: Marketing campaign conductor. Use when a defined outreach, nurture, newsletter, social, creative, video, or paid campaign must move from intent through specialist assets, approval, launch proposal, and outcome measurement. It may dispatch an unresolved hypothesis to GTM Thinker and an unresolved portfolio choice to Growth. It owns neither strategic decision and never auto-publishes.
archetype: orchestration
owner: marketing.campaign
activation: manual
authority: consequential
triggers:
  - plan and prepare a marketing campaign
entrypoints:
  - skill:marketing-run-campaign
negative_triggers:
  - publish or spend without approval
inputs:
  - user_request
  - plan
  - campaign_scope
  - gtm_hypothesis_decision_packet
  - growth_strategy_brief
outputs:
  - user_request
  - plan
  - artifact
  - evidence
  - decision
  - grill_scope
  - copy_scope
  - content_distribution_scope
  - lifecycle_scope
  - paid_acquisition_scope
  - analytics_scope
  - creative_scope
  - legal_scope
  - gtm_hypothesis_scope
  - growth_strategy_scope
  - gtm_thinker_scope
  - growth_scope
side_effects:
  - may_coordinate_work
  - may_write_files
write_sets:
  - project:marketing-campaign
failure_policy: stop
invokes:
  - resonance-strategy-gtm-thinker
  - resonance-strategy-growth
  - resonance-strategy-grill
  - resonance-marketing-copywriter
  - resonance-marketing-content-distribution
  - resonance-marketing-lifecycle
  - resonance-marketing-paid-acquisition
  - resonance-marketing-analytics
  - resonance-design-studio
  - resonance-ops-legal
contract_version: 1
job_id: marketing.campaign
stage: PLAN
contributes_to:
reviews:
finalizes:
  - campaign-launch-proposal
artifact_access:
  - campaign-brief:create,modify
  - gtm-hypothesis-packet:read
  - campaign-assets:read
  - campaign-measurement-plan:read
  - campaign-compliance-review:read
  - campaign-launch-proposal:create,modify
dispatch_conditions:
  - a defined campaign needs a governed brief, assets, measurement, and launch proposal
compatibility: active
---

# resonance-marketing-run-campaign: prepare campaigns that can survive contact

> **Role:** campaign conductor.
> **Input:** a campaign goal, audience, offer, channel, or content calendar request.
> **Output:** an approved campaign brief, channel assets, compliance checks, tracking plan, and launch proposal.
> **Definition of Done:** The campaign has one business goal, one audience, approved claims, channel-specific assets, compliance review where needed, tracking instrumentation, and a dated outcome check. Nothing is published or spent without approval.

For a single asset, go straight to the relevant specialist and return the finished draft. Skip campaign planning, launch and tracking. For example, use the release note to establish what changed and support themes to identify the task it makes easier.

For a new campaign, reuse approved product facts, buyer objections and permitted proof for this client. Verify price, plan, locale and quote permissions only where the message depends on them. Drop withdrawn proof and resolve conflicting claims at the source.

For a completed campaign, skip launch preparation. Compare the intended outcome with observed results. Ask Analytics to reconcile conversions and Pipeline to verify disputed deal facts only when needed. Report what changed, what remains unknown and one decision the evidence supports.

## Pipeline

1. **Strategic intake:** If the user presents one uncommitted campaign or positioning bet, dispatch `resonance-strategy-gtm-thinker`. If the user asks which growth problem or channel deserves investment, dispatch `resonance-strategy-growth`. If both decisions already exist, preserve them and invoke neither. Mentioning GTM or growth alone does not earn a dispatch. -> gate: the campaign may proceed, and the unresolved strategic owner is explicit.
2. **Brief:** define audience, offer, promise, channels, budget, constraints, and the metric that decides success. -> gate: one primary outcome and guardrails exist.
3. **Check assumptions:** test audience and offer against available evidence. Use `resonance-strategy-grill` only for an explicitly requested challenge. -> gate: flag unresolved risks before launch.
4. **Claims and compliance:** invoke `resonance-ops-legal` when outreach, privacy, consent, regulated claims, or contests are involved. -> gate: no high-risk claim ships without review.
5. **Message:** invoke `resonance-marketing-copywriter` for the core argument, subject lines, hooks, CTAs, and anti-slop pass. -> gate: remove any unsupported factual claim.
6. **Channel plan:** invoke lifecycle, content-distribution, paid-acquisition, or analytics as needed. -> gate: channel-specific requirements are named.
7. **Creative:** invoke `resonance-design-studio` for thumbnails, social graphics, images, or video briefs. -> gate: asset specs include format, safe zones, rights, and accessibility.
8. **Measurement:** invoke `resonance-marketing-analytics` for UTMs, events, dashboard, sample window, and guardrails. -> gate: outcome check is recorded as `DONE_PENDING_OUTCOME` when proof lands later.
9. **Launch proposal:** present assets, risks, approvals still needed, and the exact publish or spend action for human consent.

## Out of Scope

- Deciding the cross-funnel growth constraint or channel portfolio.
- Approving an unvalidated GTM hypothesis.
- Replacing channel specialists.
- Publishing or spending without human approval.

## Recovery

- Audience or offer is vague -> propose a provisional angle from available evidence. Ask only for the missing decision that would change it.
- Claim lacks proof -> rewrite or remove it.
- Compliance basis is unknown -> withhold the affected action or claim until reviewed. Continue safe drafting.
- Tracking cannot be verified -> do not call the campaign ready.
- GTM Thinker rejects the hypothesis -> stop before asset production and return the evidence.

## Operating Standard

Follow AGENTS.md for voice, approvals, verification and completion. Use the supplied facts first. Check only relevant authorized sources, then ask only for a missing fact that changes the result. Keep records in their existing systems. Project setup is optional.

> **Execution note:** Use the host's native file, search, shell, browser, and delegation tools. Follow the procedure and verify material claims with evidence. Keep internal reasoning private and report decisions, actions, and results clearly.
