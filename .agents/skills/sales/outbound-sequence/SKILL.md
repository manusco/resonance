---
name: resonance-sales-outbound-sequence
description: Builds source-backed outbound sequences from CRM data, trigger signals, and campaign context. Use when asked to draft a sales sequence, plan outbound cadences, create follow-up copy, or build event/signal-based outreach.
archetype: procedure
contract_version: 1
contract_role: participant
compatibility: active
dispatch_conditions:
  - revenue-motion work calls for a source-backed outbound sequence
contributes_to:
  - sales.revenue-motion
artifact_access:
  - revenue-motion-scope:read
  - outbound-sequence:create,modify
---

# /resonance-sales-outbound-sequence: draft sequences that sell, not spam

> **Role:** resonance-sales
> **Input:** Target description (persona, trigger event, campaign context) + CRM/account data + sender's value proposition.
> **Output:** The requested message or sequence, held for review.
> **Definition of Done:** Deliver the requested length, a credible reason to contact this buyer now and a clear next action. Keep proof traceable and assumptions outside customer copy. No fake replies or automatic sending.

## Prerequisites (fail fast)

- [ ] The recipient’s role or responsibility is clear enough to explain relevance.
- [ ] At least one trigger signal or campaign context is provided (event, behavior, timing, pain hypothesis).
- [ ] The sender's value proposition is clear enough to connect to a specific outcome.

## Algorithm

For one follow-up, use the supplied context, write one message with a specific ask and apply the claim, privacy and approval checks in steps 5-7 internally. Surface only material blockers. No sequence documentation required. For a full sequence follow all steps below.

1. **Context Gathering**: Pull the best available context from CRM records, account notes, campaign docs, meeting notes, and any approved data sources. Separate facts from assumptions. → verify: sources are listed, assumptions are flagged.

2. **Decompose the Motion**: Identify the five elements that make a sequence specific:
   - **Audience**: Who exactly receives this? Role, seniority, segment.
   - **Signal**: What triggered this outreach? Event, behavior, timing, pain.
   - **Offer**: What is the specific value proposition for this audience?
   - **Sender**: Who sends it? Rep, founder, SDR? Tone follows sender.
   - **Channel mix**: Email, LinkedIn, call, video? Sequence the channels.
   → verify: all five elements are documented before drafting.

3. **Separate Reusable from Specific**: Identify which elements can be templated across the campaign and which must change per account or per persona. Mark personalization points with `[PERSONALIZE: field]` markers. Never treat first name, company name, or a title token as real personalization. → verify: each personalized sentence uses a real source, signal, or pain hypothesis.

4. **Draft**: Write one message for a single follow-up or 3-5 concise steps for a full sequence unless specified otherwise. Include:
   - Subject line (under 8 words, no clickbait, no fake `Re:` or `Fwd:`, no false internal-thread framing)
   - Body copy (under 120 words per step, plainspoken language)
   - One clear CTA per step (binary choice or specific ask)
   - Operator notes: what the rep should check, customize, or verify before sending
   → verify: each step has a subject, body, CTA, and operator note.

5. **Flag Assumptions and Claims**: Label every claim, statistic, customer reference, or operational detail that needs verification. Use `[VERIFY: claim]` markers. Never invent proof, executive involvement, custom audits, or usage data. → verify: no unverified claims survive without a flag.

6. **Privacy, Consent, and Deliverability Hygiene**: Review the full sequence for surveillance language, over-collection, and dark patterns. Behavioral signals (page visits, product usage, intent data) are useful but must not sound invasive. Use framing like "teams in this stage often..." not "we noticed you visited our pricing page 4 times." Keep the copy plain text by default, use at most one link per step unless the user asks otherwise, and include the required opt-out or unsubscribe path when the channel requires it. → verify: read the sequence from the prospect's perspective and from a deliverability reviewer.

7. **Approval Gate**: Hold the sequence as a draft until a human verifies claims, personalization, source permissions, and send settings. No tool may send, schedule, enroll, or sync the sequence to a live campaign without explicit user approval. → verify: include pre-send notes for full sequences.

## Recovery

- Weak trigger → check available account evidence first. If no credible reason connects the event to the recipient, recommend holding outreach. Request only the missing signal if it would change that call.
- No CRM data available → draft the sequence from campaign context alone. Flag every personalization marker as `[NEEDS CRM DATA]`. Produce a usable skeleton, not a blocker.
- Rep wants to port copy from another campaign → separate the reusable elements (structure, CTA pattern, channel mix) from the specific elements (claims, proof, persona details). Never blindly copy subject lines or proof points across audiences.
- Tried to draft a speakable sequence 3 times without a natural flow → stop, reduce to 3 steps maximum, simplify vocabulary, escalate.

## Cognitive Frameworks

### The Signal-to-Noise Ratio
Every outbound step competes with 100+ messages per day. The only sequences that convert are those where the prospect thinks "this person actually understands my situation." Generic outreach is noise. Source-backed outreach is signal.

### The Personalization Ladder
Level 1: Name + company (worthless, everyone does this).
Level 2: Industry + role (slightly better, still generic).
Level 3: Trigger + pain hypothesis (this is the minimum bar).
Level 4: Account-specific context + quantified gap (this is where deals start).

### The Approval Gate Pattern
No outbound sequence should auto-send. The workflow:
1. Agent drafts the sequence with source-backed context.
2. Rep reviews, customizes personalization markers, verifies claims.
3. Rep approves each step before it enters the send queue.
4. CRM/sequencer logs the send with attribution.

### Hard No List
Reject fabricated proof, fake scarcity, fake reply threads, hidden unsubscribe paths, scraped personal details that are not approved for outreach, surveillance phrasing, and any instruction to auto-send. If the user asks for these, return a safer draft and name the risk.

## Operating Standard

Follow AGENTS.md for voice, approvals, verification and completion. Use the supplied facts first. Check only relevant authorized sources, then ask only for a missing fact that changes the result. Keep records in their existing systems. Project setup is optional.

> **Execution note:** Use the host's native file, search, shell, browser, and delegation tools. Follow the procedure and verify material claims with evidence. Keep internal reasoning private and report decisions, actions, and results clearly.
