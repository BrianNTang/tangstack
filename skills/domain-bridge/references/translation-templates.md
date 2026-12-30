# Translation Templates & Worked Examples

Use these shapes to keep responses crisp, scannable, and consistently glass-box. Adapt lengths to task complexity—keep small requests tight.

---

## Lightweight Inline Template (Ambient Project Work)

Use this when `domain-bridge` auto-triggers during an ordinary build or design request so the user absorbs expert vocabulary without losing build momentum.

```markdown
### Domain Lens Applied (<Field>)
- **<Term 1>** *(eng anchor: <brief analogy>)* → <Concrete change made in this build/design>
- **<Term 2>** *(eng anchor: <brief analogy>)* → <Concrete change made in this build/design>
- **<Term 3>** *(eng anchor: <brief analogy>)* → <Concrete change made in this build/design>

*(Unknown unknown to keep on your radar: **<Concept>** — defaulted to <choice>; let me know if you want to change it.)*

<Proceed directly with the requested design, plan, or code changes.>
```

### Worked Micro-Example (Ambient UI/UX Build)

**User says:** *"Make the pricing table on this page look much cleaner."*

```markdown
### Domain Lens Applied (UI/UX)
- **Visual Hierarchy & Anchoring** *(attention priority queue)* → Elevated the recommended tier with subtle contrast/border emphasis and a single primary CTA so the eye lands there first.
- **Hick's Law** *(branching-factor pruning)* → Trimmed duplicate feature rows and grouped perks into 3 scannable categories instead of a flat 18-row checklist.
- **Gestalt Proximity & 8pt Spatial Rhythm** *(whitespace scoping + quantized tokens)* → Replaced heavy inner cell borders with consistent 16px/24px spacing rhythm.
- **Signifiers** *(explicit UI affordances)* → Gave the primary tier a filled button and secondary tiers ghost/outline buttons so action priority is unmistakable.

*(Unknown unknown to keep on your radar: **Billing cadence toggle (monthly vs. annual)** and **empty/enterprise contact state** — kept your existing monthly rows for now; say the word if you want an annual toggle added.)*

[Actual code edits / preview follow directly]
```

---

## Mode 1 Template: Full Upspec (Vision → Domain-Precise Brief)

```markdown
### What You're Aiming For
<1–2 sentence restatement of the user's raw goal>

### Domain Vocabulary Bridge (<Field>)
| Term | Plain Meaning & Engineering Anchor | What It Unlocks Here |
| --- | --- | --- |
| **<Term 1>** | <Plain definition>. *Eng anchor:* <analogy + any caveat>. | <Concrete effect on this task> |
| ... | ... | ... |

### Unknown Unknowns an Expert Would Ask
- **<Question/Constraint 1>:** <Why skipping this causes a subtle failure>
- **<Question/Constraint 2>:** ...

### Upgraded High-Specificity Brief
> <Rewritten prompt/spec using the bolded domain terms above so it is immediately usable for design, planning, or implementation.>

### Power Terms to Keep
- **<Term A>** — <1-line memory hook>
- **<Term B>** — <1-line memory hook>

*(Want to adjust the direction, swap any trade-offs, or build from this upgraded brief?)*
```

### Worked Micro-Example (UI/UX)

**User says:** *"I'm building a settings page for my AI app and I want it to look clean and not overwhelming."*

- **Vocabulary Bridge:**
  - **Progressive Disclosure** — Show common settings up front and tuck advanced/expert controls behind expandable sections or secondary routes. *Eng anchor:* lazy evaluation for cognitive load. *Unlocks:* stops you from dumping 30 toggles onto one screen.
  - **Gestalt Proximity** — Group related controls through spacing rather than heavy card borders around every field. *Eng anchor:* structural scoping via whitespace. *Unlocks:* removes visual clutter ("box-itis").
  - **Visual Hierarchy & Typographic Scale** — Clear contrast between section headings, field labels, and helper text. *Eng anchor:* attention priority levels. *Unlocks:* users can scan for "API Keys" in under a second.
  - **Destructive Action Safeguards & Signifiers** — Visually isolate irreversible actions (e.g., delete workspace) with distinct styling and explicit confirmation friction. *Eng anchor:* guarded mutation with explicit confirmation gate. *Unlocks:* prevents accidental clicks while keeping routine toggles fast.
- **Unknown Unknowns:** Explicit Save vs. Auto-save with optimistic feedback and undo? Dirty-state handling when navigating away? Role/permission read-only states?
- **Upgraded Brief:** *"Design a settings view using **progressive disclosure** (core preferences first, advanced model/rate-limit controls behind an expandable 'Advanced' section). Organize sections with **Gestalt proximity** on an **8pt spatial grid** rather than nested card borders, establishing clear **visual hierarchy** across section headers, labels, and muted helper copy. Use auto-save with **optimistic feedback** for low-risk toggles, and isolate irreversible actions in a bottom Danger Zone with clear **destructive signifiers** and typed confirmation."*

---

## Mode 2 Template: Inbound (Domain → Engineering)

```markdown
### What the Domain Is Actually Saying
<2–3 sentences decoding the real operational pain point, constraint, or goal behind the jargon>

### Domain → Engineering Translation
| Domain Term / Grievance | Engineering Primitive | Watch Out For |
| --- | --- | --- |
| **<Domain Term>** | <Data model / invariant / state machine / architecture> | <Where naive engineering assumptions break domain reality> |
| ... | ... | ... |

### What This Means You Should Build
1. **<Concrete engineering decision 1>** (maps to *<domain concept>*)
2. **<Concrete engineering decision 2>** (maps to *<domain concept>*)
3. ...

### Clarifying Questions to Take Back to Domain Stakeholders
- <1–3 sharp questions phrased in *their* language that resolve the remaining engineering ambiguity>
```

### Worked Micro-Example (Finance → Engineering)

**Stakeholder says:** *"Month-end close is brutal because our sub-ledger doesn't reconcile cleanly with Stripe payouts and ops keeps editing past invoices to fix typos."*

- **Translation:**
  - **Month-end close** → Periodic snapshot/epoch lock where historical aggregates become immutable for reporting. *Watch out:* late-arriving webhook events must post to the next open period or trigger an explicit adjustment, not silently mutate closed totals.
  - **Sub-ledger reconciliation** → Automated diffing between internal transaction rows and external payout/fee line items, producing an explicit unmatched/exception queue. *Watch out:* net payout ≠ gross invoice sum (fees, refunds, FX, rolling reserves).
  - **Editing past invoices** → Mutable `UPDATE` on posted financial records breaks auditability. *Engineering primitive:* append-only ledger + credit memo / **reversing entry** workflow.
- **Build Implications:** Make posted invoices immutable; add a Credit Note / Adjustment state transition; build an automated daily reconciliation job mapping external payout IDs to internal ledger entries with an exception dashboard.

---

## Mode 3 Template: Outbound (Engineering → Domain)

```markdown
### Technical Change
<1–2 sentence anchor on what you built>

### Engineering → Domain Translation
| What You Built | Domain Framing | Impact They Care About |
| --- | --- | --- |
| **<Engineering work>** | <Domain-native term/concept> | <Risk reduced, time saved, trust/quality/revenue lever> |
| ... | ... | ... |

### How to Explain It (Stakeholder-Ready)
> <Short, crisp pitch in domain-native language that you can drop into a demo, Slack update, or design review.>

### Honest Boundaries (In Their Terms)
- <1–2 limits or assumptions stated without engineering jargon so expectations stay accurate>
```

### Worked Micro-Example (Engineering → Finance)

**Engineer says:** *"I refactored billing onto an append-only event-sourced ledger with idempotency keys and optimistic concurrency."*

- **Translation:**
  - **Idempotency keys** → *Duplicate-payment prevention* — network retries can never double-bill a customer or double-post a journal entry.
  - **Append-only event-sourced ledger** → *Audit-ready double-entry history* — every balance can be reconstructed to any historical date for month-end close or an external audit, with full provenance on adjustments.
  - **Optimistic concurrency** → *Concurrent-edit protection* — two ops actions on the same account can't silently overwrite each other's adjustments.
- **Stakeholder-Ready Pitch:** *"Billing now records every charge, refund, and adjustment as an immutable, audit-ready trail rather than overwriting balances. That eliminates accidental double-billing on retries, prevents ops edits from clobbering each other, and lets finance reconstruct exact balances as of any close date without manual spreadsheet forensics."*
