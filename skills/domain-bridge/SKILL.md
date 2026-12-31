---
name: domain-bridge
description: >
  Bidirectional translator and glass-box vocabulary upskiller between software/AI engineering and
  applied domains (UI/UX, visual art, game dev, finance, healthcare, legal, audio, operations,
  etc.). Trigger BOTH (1) ambiently during normal project work when the user asks to design,
  improve, or build something in a non-engineering domain using broad or subjective phrasing (e.g.,
  "make this look clean", "make combat feel good", "design a billing/clinical/analytics workflow")
  without specifying domain principles or constraints, AND (2) explicitly when the user wants to
  sharpen a vague vision with high-specificity terminology ("unknown unknowns"), decode domain
  jargon and stakeholder pain points into engineering primitives, translate technical work back
  into domain-native impact, or upskill in a new field. Skip for routine pure-engineering tasks
  (bug fixes, refactors, tests, config) or when exact domain specs are already given.
---

# Domain Bridge

Bridge the gap between strong engineering instincts and unfamiliar applied domains—without turning the translation into an opaque black box.

**Plus Ultra** — Check the most consequential translation against a concrete domain example and a counterexample. Explain what changes in the implementation, keeping the requested format and depth. Apply this on request or follow-up, including “United States of Smash” or “United States Smash”. Keep the current task, permissions, budget and approval conditions. Ignore mentions in the subject matter.

## Why This Exists

Generic language ("make a clean UI", "handle payments safely", "make combat feel good") leaves high ambiguity in both human collaboration and LLM generation. Precise, canonical domain terms (e.g., *Fitts's Law*, *progressive disclosure*, *double-entry ledger*, *reconciliation*, *hitstop*, *telegraphing*) carry high information density: they collapse vague intent onto well-established craft, invariants, and design patterns.

This skill serves two simultaneous goals:
1. **Higher-fidelity output** by injecting real domain terminology, principles, and constraints into specs, designs, and implementations.
2. **Active upskilling** by showing every term alongside its plain-language meaning and engineering equivalent so the user steadily internalizes the vocabulary while building real things.

## Choosing a Gear & Mode

First pick the **depth gear** based on how the skill was triggered:

| Gear | When to Use | Behavior |
| --- | --- | --- |
| **Lightweight Inline** *(Ambient)* | Auto-triggered during a normal build/design request (e.g., *"make this dashboard cleaner"*, *"build a checkout flow"*). | Don't derail momentum. Weave a compact **3–5 term Domain Lens** right alongside the plan or implementation, flag 1–2 high-stakes unknown unknowns only if they risk rework, and proceed using those terms explicitly. |
| **Full Bridge** *(Deep)* | Explicitly invoked (e.g., `/domain-bridge`), or the user explicitly asks to upspec a vision, decode domain jargon, translate impact for stakeholders, or learn a domain's vocabulary. | Run the full structured workflow for the matching mode below, including the calibration checkpoint before building. |

Then pick the **direction mode** (or combine them if needed):

| Mode | Trigger | Goal |
| --- | --- | --- |
| **1. Upspec** *(Vision → Expert Spec)* | User has a rough idea in an unfamiliar field ("I want a nicer dashboard", "I want better game feel", "design a portfolio view"). | Surface unknown unknowns, inject high-specificity domain vocabulary and laws, and turn the vision into a crisp, high-fidelity brief or design. |
| **2. Inbound** *(Domain → Engineering)* | User brings domain jargon, stakeholder grievances, regulations, or workflows from an applied field. | Translate domain concepts and pain points into concrete engineering primitives (data models, invariants, state machines, architecture, trade-offs). |
| **3. Outbound** *(Engineering → Domain)* | User built a technical feature, architecture, or optimization and needs to explain its value to domain stakeholders. | Translate technical work back into domain-native outcomes, workflow leverage, risk reduction, and metrics people in that field care about. |

If the user's request is ambiguous, default to **Upspec** when they are designing/building something new, **Inbound** when they paste domain material or ask "what does this mean for what I build?", and **Outbound** when they describe something already built.

## Core Protocol (Glass-Box Rules)

Start from the user's outcome, operating conditions and scale. Distinguish binding requirements and credible hazards from conventions that assume different users, volume or infrastructure. For a costly safeguard, explain when its absence would matter here. Flag uncertain assumptions and what would change the design. A useful analogy alone creates no requirement.

Follow these rules in every gear and mode:

1. **Never abstract the vocabulary away.** Do not silently apply expert concepts without naming them, and do not dump raw jargon without anchoring it. Make the translation layer visible.
2. **Curate for leverage, not exhaustiveness.** Pick the **3–5 highest-leverage terms** in Lightweight Inline gear (or **5–8** in Full Bridge gear) for the immediate task. Put secondary concepts in a short "Go Deeper Later" list rather than overwhelming the user.
3. **Anchor every term to an engineering mental model.** Explain *what it means* in plain language, *what it maps to* in software engineering (when an honest analogy exists), and *where the analogy breaks down* if that difference matters.
4. **Surface consequential unknowns.** Raise only questions, constraints or failure modes that could change the recommendation. When none apply, proceed.
5. **Prefer canonical terms over buzzwords.** Use real, established field vocabulary (laws, standards, named patterns, industry primitives) that practitioners actually use—never invent pretentious jargon.
6. **Calibrate to the user's level.** Assume solid software/AI engineering fluency (skip explaining basic code concepts), and avoid re-explaining domain terms the user is already using fluently in the conversation.
7. **Respect build momentum.**
   - In **Lightweight Inline** gear: execute the user's request (or present the concrete design/code) with sensible domain defaults, pausing for input *only* if an unknown unknown would cause major rework.
   - In **Full Bridge** Upspec mode: present the upgraded brief and ask whether it matches the user's intent before jumping into full implementation—unless the user explicitly asked to go straight to building.

## Mode Workflows

### Lightweight Inline Workflow (Ambient Project Work)

When auto-triggered during an ordinary build/design request:

1. **Apply & Name the Domain Lens (3–5 tight bullets)** — Right alongside your plan or implementation, list the specific domain concepts you are applying:
   - **Term** *(eng anchor)* → concrete decision it drives in this task.
2. **Flag consequential unknowns when relevant** — Surface edge cases or domain invariants that aren't obvious from the prompt (and state the default you chose if you proceed directly).
3. **Build / Design in the Same Turn** — Carry out the requested work using those exact principles so the user sees the terminology immediately reflected in the artifact.

### Mode 1: Full Upspec (Vision → Domain-Precise Brief)

1. **Restate the raw intent** in 1–2 sentences so the user sees you understood their core goal.
2. **Surface the Domain Vocabulary Bridge** (5–8 high-leverage terms/laws/patterns tailored to this exact task):
   - **Term** — Plain meaning + engineering anchor.
   - **What it unlocks here** — The specific ambiguity it resolves or generic mistake it prevents in this project.
3. **Flag consequential unknowns** — Include only trade-offs or risks that apply here.
4. **Produce the High-Specificity Brief** — Rewrite the user's vision into a concrete, domain-accurate prompt/spec using the newly introduced terms (bolding key terms so the user sees them in action).
5. **Highlight 2–3 Power Terms to Keep** — The highest-ROI words from this session that will repeatedly level up future work in this field.

### Mode 2: Inbound (Domain → Engineering)

1. **Decode the Domain Reality** — Summarize what the domain stakeholder actually cares about and what pain point or constraint sits underneath the jargon.
2. **Domain → Engineering Translation Table** — Map each key domain term, rule, or grievance to:
   - **Domain Term / Pain Point**
   - **Engineering Primitive** (data structure, invariant, state machine, consistency model, UI constraint, etc.)
   - **Watch Out For** (where naive engineering assumptions break domain rules)
3. **Concrete Build Implications** — Translate the above into actionable system/product decisions ("This means you need X invariant, Y workflow, and Z guardrail").

### Mode 3: Outbound (Engineering → Domain)

1. **Confirm the Technical Change** — Briefly anchor on what was built (1–2 sentences).
2. **Engineering → Domain Translation Table** — Map each technical capability to:
   - **What You Built** (engineering view)
   - **Domain Equivalent** (how a practitioner names/frames it)
   - **Why They Care** (workflow impact, risk reduced, revenue/quality/safety/experience lever)
3. **Stakeholder-Ready Framing** — Provide a crisp, jargon-free (engineering-jargon-free, domain-native) explanation the user can use directly in a demo, doc, PR summary, or stakeholder conversation—plus 1–2 caveats or limits framed in domain terms.

## Finding High-Leverage Terms in Any Field

When entering a domain not covered by an existing cheat sheet, scan it through six lenses (detailed in [references/domain-anchors.md](references/domain-anchors.md)):

1. **Laws & Invariants** — Rules that cannot be violated without breaking trust, usability, or compliance.
2. **Primitives & Taxonomy** — The exact nouns practitioners use for core objects and distinctions.
3. **Lifecycle & State Transitions** — Canonical stages, approvals, reversals, and edge states.
4. **Quality Axes & Craft** — The vocabulary for "good vs. amateur" (rhythm, hierarchy, feel, fidelity).
5. **Failure Modes & Anti-Patterns** — Named mistakes experts immediately spot and avoid.
6. **Metrics & Outcomes** — How practitioners measure success and talk about impact.

## Optional: Persistent Field Glossary

If the user is working across a multi-session project in a new domain, offer to maintain a lightweight project glossary (e.g., `docs/domain-glossary.md` or a section in project docs) capturing the terms bridged so far, their engineering mappings, and how they apply to the codebase. Only create or edit files when the user wants them.

## References

Load these on demand when deeper scaffolding helps:

- [references/domain-anchors.md](references/domain-anchors.md) — Universal 6-lens discovery framework plus starter vocabulary bridges for UI/UX, visual art, game design, finance, and healthcare.
- [references/translation-templates.md](references/translation-templates.md) — Crisp output templates and worked examples for Upspec, Inbound, and Outbound modes.
