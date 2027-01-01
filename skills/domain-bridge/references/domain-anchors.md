# Domain Anchors & Discovery Framework

Use this reference to quickly identify high-information-density terms, canonical laws, and honest engineering analogies when bridging into any domain.

## The 6-Lens Universal Discovery Framework

For **any** domain (deep engineering sub-domains like static analysis, distributed systems, or cryptography, and non-engineering fields like maritime logistics, clinical trials, music mastering, or commercial real estate), extract the highest-leverage terms by probing six lenses:

1. **Laws & Invariants** — What are the non-negotiable physical, perceptual, financial, or regulatory rules? *(Engineering analog: type invariants, ACID guarantees, conservation laws.)*
2. **Primitives & Taxonomy** — What subtle distinctions have separate nouns because conflating them causes bugs? *(e.g., auth vs. authz; settlement vs. authorization; lead vs. lag indicator.)*
3. **Lifecycle & State Transitions** — What are the canonical states, handoffs, and reversal mechanisms? *(e.g., draft → posted → voided/reversed, never hard-deleted.)*
4. **Quality Axes & Craft** — What specific dimensions replace vague words like "nice", "clean", or "smooth"? *(e.g., typographic scale, optical alignment, anticipation frames, signal-to-noise ratio.)*
5. **Failure Modes & Anti-Patterns** — What named mistakes immediately signal amateur work or cause real-world harm? *(e.g., dark patterns, false affordances, orphan records, alert fatigue.)*
6. **Stakeholder Metrics** — How do practitioners measure value, risk, or success? *(e.g., time-to-task, slippage, basis points, readmission rate, retention curve.)*

---

## Starter Domain Anchor Maps

These are high-leverage starting points—always select only the subset relevant to the user's actual task.

### UI/UX & Human-Centered Design

| Domain Term | Plain Meaning | Engineering Anchor | What Ambiguity It Collapses |
| --- | --- | --- | --- |
| **Fitts's Law** | Time to hit a target depends on its size and distance. | Hitbox geometry / latency minimization. | Replaces "make buttons easy to click" with concrete sizing & placement near cursor/thumb zones. |
| **Hick's Law** | Decision time grows logarithmically with number and complexity of choices. | Branching factor / search space pruning. | Replaces "keep it simple" with reducing simultaneous choices and grouping options. |
| **Jakob's Law** | Users spend most time on other apps and expect yours to behave similarly. | Principle of least astonishment / convention over configuration. | Prevents reinventing familiar controls (search, modals, shortcuts) unnecessarily. |
| **Gestalt Principles** *(Proximity, Similarity, Continuity, Figure-Ground)* | People visually group elements by closeness, shared style, alignment, and contrast. | Scoped blocks / structural grouping without needing explicit borders. | Replaces "organize the page" with whitespace-driven hierarchy instead of box-border clutter. |
| **Visual Hierarchy & Typographic Scale** | Deliberate ordering of attention via size, weight, contrast, and modular font ratios. | Priority queue for human attention. | Stops every element from shouting at the same visual volume. |
| **Affordance & Signifier** | Affordance = what an object can do; signifier = the visual cue showing how to use it. | Public API surface vs. type signature / affordance hints. | Prevents "mystery meat" UI where clickable things look static or static badges look like buttons. |
| **Progressive Disclosure** | Show only what's needed now; reveal advanced controls on demand. | Lazy loading / layered abstraction. | Keeps power-user workflows clean without dumbing them down. |
| **Spatial Rhythm (e.g., 4pt / 8pt grid)** | Consistent spacing increments across padding, gaps, and layout. | Quantized grid / design tokens. | Eliminates subtle "something feels off" visual jitter. |
| **Optimistic UI & Perceived Latency** | Reflect likely success immediately and reconcile on response; use skeletons/micro-feedback. | Speculative execution with rollback. | Makes an app feel instant even when network latency is unchanged. |

*Common Unknown Unknowns in UI/UX:* Empty states, error recovery paths, loading/skeleton states, keyboard/focus order, responsive breakpoints, cognitive load under real (messy) data rather than idealized mock data.

---

### Visual Art & Art Direction

| Domain Term | Plain Meaning | Engineering Anchor | What Ambiguity It Collapses |
| --- | --- | --- | --- |
| **Value Structure (Notan)** | Light-vs-dark contrast map independent of color hue. | Grayscale luminance signal before chroma encoding. | If a design fails in grayscale, color won't save readability or focal clarity. |
| **Focal Point & Visual Flow** | Where the eye lands first and the path it travels across the frame. | Entry point and control flow of attention. | Prevents cluttered compositions where everything competes equally. |
| **Negative Space** | Intentional empty area that frames and isolates subjects. | Signal-to-noise headroom / whitespace delimiters. | Stops "filling every pixel" instincts. |
| **Color Hierarchy (60-30-10) & Semantic Color** | Dominant neutral, secondary support, rare accent; consistent meaning for status colors. | Tokenized palette with reserved semantic channels. | Prevents rainbow dashboards and conflicting status cues. |
| **Optical Alignment** | Adjusting shapes visually so they *look* aligned even if mathematically off-center (e.g., play triangles). | Perceptual calibration vs. raw bounding-box math. | Fixes icons and typography that look subtly crooked despite `align-items: center`. |
| **Surface Elevation & Lighting Model** | Consistent light direction, shadow softness, and layering depth. | Z-index with physically coherent shading rules. | Prevents flat mud or heavy, muddy drop shadows. |

---

### Game Design & Game Feel

| Domain Term | Plain Meaning | Engineering Anchor | What Ambiguity It Collapses |
| --- | --- | --- | --- |
| **Core Loop** | The repeatable minute-to-minute cycle of action → feedback → reward → progression. | Tight inner event loop / state-reward cycle. | Anchors scope so features serve the primary loop instead of bloating menus. |
| **Game Feel ("Juice")** | Micro-feedback (screen shake, sound pitch, particles, easing, hitstop) making inputs feel tactile. | High-frequency closed-loop I/O feedback. | Turns mechanically working controls into something that actually feels responsive. |
| **Anticipation, Active, Recovery Frames** | Wind-up, impact, and cooldown phases of an action. | Three-phase state machine with cancellation windows. | Replaces "make combat feel good" with tunable timing curves and fairness. |
| **Input Buffering & Coyote Time** | Accepting slightly early inputs before recovery ends, or slightly late jumps after leaving a ledge. | Forgiving temporal tolerance windows on state transitions. | Makes controls feel "fair and crisp" instead of frustratingly strict. |
| **Telegraphing** | Clear visual/audio cues announcing an incoming event before impact. | Pre-event notification / readable state transition. | Ensures difficulty feels learnable rather than cheap. |
| **Faucets & Sinks** | Sources generating resources and mechanisms draining them. | Producers/consumers & equilibrium control in a resource economy. | Prevents runaway inflation or deadlocked progression. |

---

### Finance & FinTech

| Domain Term | Plain Meaning | Engineering Anchor | What Ambiguity It Collapses |
| --- | --- | --- | --- |
| **Double-Entry Ledger** | Every movement has equal debits and credits across accounts; net sum is always zero. | Append-only event log with a conservation invariant (`sum == 0`). | Prevents mutating a single `balance` column where money can silently vanish or duplicate. |
| **Authorization vs. Clearing vs. Settlement** | Holding funds, exchanging transaction details, and final irrevocable movement of money. | Two-phase commit / async state machine with eventual finality. | Explains why "paid" is not a boolean and why balances have *pending* vs. *available* vs. *posted*. |
| **Reconciliation** | Matching internal records against external bank/processor statements and resolving breaks. | Diffing two distributed sources of truth + exception queue. | Surfaces that external truth can diverge (fees, chargebacks, partial settlements). |
| **Adjusting / Reversing Entry** | Fixing errors by posting a new offsetting entry rather than editing history. | Immutable append-only log with compensating transactions. | Protects auditability; *analogy note:* accounting rules also govern period close and tax reporting, not just log immutability. |
| **Idempotency & Cut-off Windows** | Retrying a payment never charges twice; business days have strict timezone/cut-off boundaries. | Deduplication keys + deterministic batch/epoch boundaries. | Prevents double-charges and off-by-one-day reporting mismatches. |
| **Basis Points (bps) & Rounding Rules** | 1 bps = 0.01%; financial math requires fixed-point decimals and explicit rounding (e.g., banker's rounding). | Exact integer minor-units / fixed-point arithmetic (never IEEE-754 floats). | Prevents penny drift and compliance failures. |

---

### Healthcare & Clinical Workflows

| Domain Term | Plain Meaning | Engineering Anchor | What Ambiguity It Collapses |
| --- | --- | --- | --- |
| **Triage & Acuity** | Prioritizing patients by urgency and severity, not FIFO order. | Priority queue with strict SLA escalation tiers. | Prevents designing clinical queues as flat chronological lists. |
| **Alert Fatigue** | Clinicians ignoring warnings because too many low-signal popups fire. | High false-positive rate degrading operator response to true positives. | Forces strict signal-to-noise thresholds and tiered interruptions. |
| **Clinical Decision Support (CDS)** | Contextual guidance surfaced at the point of care (warnings, dosing, guidelines). | Inline rule/ML inference constrained by explainability and override logging. | Clarifies that suggestions must show rationale and preserve clinician authority. |
| **Chain of Custody / Provenance** | Who observed, authored, modified, or attested to a record, and when. | Cryptographic/immutable audit trail with actor + timestamp + source metadata. | Distinguishes "patient-reported" from "lab-verified" data in the schema. |
| **Interoperability (FHIR / HL7)** | Standard schemas and exchange protocols across EHRs, labs, and payers. | Typed interchange contracts / canonical DTOs. | Prevents building isolated schemas that cannot ingest or export clinical records. |
