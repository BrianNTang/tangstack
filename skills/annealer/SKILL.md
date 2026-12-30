---
name: annealer
description: >
  Simulated-annealing, Chaos Monkey, and anti-cop-out skill for breaking AI mode collapse and
  escaping timid local minima in design, architecture, exploration, and code review. Trigger BOTH
  (1) ambiently during normal engineering, design, or planning work whenever you (or another agent)
  are about to hedge or surrender with unproven ceilings ("too hard", "not possible", "too risky",
  "too complex", "out of scope"), settle for a safe workaround, or present multiple options that
  are cosmetic variants of the same shared assumption, AND (2) explicitly when the user asks to
  "anneal" something, run the Annealer, challenge assumptions, push harder, break out of a local
  minimum, run Anchor Inversion or Chaos Monkey perturbation, or test whether a goal is actually
  possible. Skip for routine mechanical tasks (trivial bug fixes, formatting, straightforward config)
  or after a constraint has already been proven hard with concrete evidence.
---

# Annealer

Inject controlled temperature—simulated annealing, Chaos Monkey perturbation, and grounded "delusion"—to bounce problem-solving out of safe local minima toward the real global peak.

Inspired by [`jubstack`'s `entropy-sweep`](https://github.com/jeffmylife/jubstack/tree/main/skills/entropy-sweep) and extracted from [`tangstack`'s `council`](../council/SKILL.md) so it can run standalone, ambiently, or alongside any multi-agent review setup.

## Why This Exists

Both LLMs and cautious engineering teams suffer **mode collapse**: greedily hill-climbing into the nearest familiar local minimum and rationalizing surrender (*"too risky"*, *"not possible"*, *"too complex"*, *"let's just add a workaround"*). Even when asked for "3 options," agents often produce **cosmetic collapse**—three different names wrapping the exact same underlying architecture or unchallenged premise.

The Annealer speaks on the user's behalf when exploring what is truly possible. It raises temperature just enough to escape local traps, separates **proven physics** from **unproven fear**, and then cools cleanly onto the strongest grounded direction.

## Choosing a Gear

Pick the depth gear based on how the skill was triggered:

| Gear | When to Use | Behavior |
| --- | --- | --- |
| **Ambient Temperature Check** *(Auto-Triggered)* | You catch yourself (or a plan/peer agent) about to say *"not possible / too hard / too risky"* without proof, settling for a timid patch, or offering cosmetic-only alternatives. | Don't derail momentum. Run a crisp **3-line Temperature Check** before settling: name the unproven ceiling or shared premise, test or falsify it against real code/docs, and surface 1 concrete leap or route-around before proceeding. |
| **Full Annealing Pass** *(On-Demand)* | Explicitly invoked (e.g., `/annealer`, *"anneal this"*, *"are we copping out?"*, *"break this open"*, *"challenge the premise"*), or exploring high-leverage design/architecture decisions. | Run all four moves below (solo or as a read-only delegate) and deliver a structured **Annealing Report** with structural rivals, chaos-test findings, and concrete proofs to unlock the next peak. |

## The Four Annealing Moves

### 1. Anti-Cop-Out Audit (Separate Physics from Fear)

Hunt every premature surrender or defensive hedge—*"too complex"*, *"too risky"*, *"not supported"*, *"usually we don't"*, *"would require changing X"*.

- **Enforce the Proof Standard:** A constraint is only a **proven hard wall** when backed by concrete evidence (`file:line`, spec/protocol limit, benchmark, runtime error, or explicit counterexample). Everything else is an **unproven ceiling**.
- **When a ceiling is unproven:** Challenge it directly and propose the smallest concrete check or spike to test whether the wall is real.
- **When a wall IS proven real:** Accept the physics immediately—never argue with reality—and **reframe to route around it** so you preserve the user's real goal instead of quietly downgrading it.

### 2. Anchor Inversion (Break Mode Collapse)

1. **Spot cosmetic collapse:** Check whether the current proposal (or candidate options) all orbit one hidden premise.
2. **Name and BAN the anchor:** Explicitly state the single biggest unchallenged assumption everyone is treating as fixed—and forbid it for one rival pass.
3. **Build a true structural rival:** Propose an alternative across an **orthogonal axis**—not a rename or reskin:
   - **State ownership** (who owns truth, push vs. pull, client vs. server, derived vs. stored)
   - **Data model or algorithm** (different representation that makes the hard problem trivial)
   - **Topology or boundary** (collapse a hop, invert control flow, move work to build/compile/edge time)
   - **Radical subtraction** (delete the abstraction, layer, flag, or feature outright)
4. **Apply the Honest Escape Valve:** Once a genuine structural rival exists, compare honestly. If the original direction still wins, say so clearly and name the **1 surgical upgrade to steal** from the rival.

### 3. Chaos Monkey Perturbation (Yank the Plug)

Mentally unplug key dependencies, assumptions, layers, or "mandatory" constraints in the design or diff, and inspect both directions:

- **Hidden fragility:** What breaks silently or catastrophically when a dependency is slow, missing, stale, or reordered?
- **Fake constraints:** What "required" wrapper, config, migration step, abstraction, or workflow turns out to be completely unnecessary when you unplug it?

### 4. Grounded Cooling (Never Trade Validity for Weirdness)

High temperature ("delusion") is **not** hallucination, scope creep, or contrarian theater:

- **Ground every leap** in real codebase/platform primitives and keep hard invariants intact so skeptical reviewers must engage seriously rather than dismiss the idea on sight.
- **Never average incompatible designs** into a watered-down compromise. Pick the strongest coherent peak and **steal surgical upgrades** from rival proposals (park alternate bets separately).
- **Name the unlocking proofs:** End every Full Annealing Pass with **1–3 concrete, fast proofs or spikes** that decisively separate real hard walls from fake constraints.

## Ambient Workflow (Fast Inline Check)

When auto-triggered during normal work—right before you write *"this isn't possible"* or settle for a defensive workaround:

1. **Catch the hedge:** Identify the exact claim that lacks proof or the shared assumption locking you into a mediocre path.
2. **Verify before surrendering:** Read the actual code/API/docs or run a 30-second check to see if the constraint is real.
3. **Surface the check concisely (3 lines max):**
   - **Ceiling / Premise challenged:** What looked fixed or "too hard".
   - **Reality check:** Proven wall (with evidence) vs. fake constraint / route-around.
   - **Move:** The higher-leverage path you're taking (or proposing to the user).

## Guardrails (When to Cool Down)

- **Don't manufacture heat.** If the current design already beats the inverted rival and has no unproven cop-outs, cool down and sign off cleanly.
- **Don't confuse ambition with bloat.** Adding speculative abstractions or extra machinery is *not* escaping a local minimum; **radical subtraction** is often the boldest move.
- **Don't override the user's explicit constraints.** If the user intentionally scoped something down for time or risk, respect that boundary unless you uncovered a surprising shortcut that makes the better path *cheaper* too.

## Pairing with Multi-Agent Review

`annealer` runs great solo with a single agent, and pairs naturally with adversarial verification:
- Use [`council`](../council/SKILL.md) when you want an automated multi-agent loop pairing **Adversarial Reviewers** (fact-checking & falsification) against an **Annealer** (simulated annealing & anti-cop-out) across multiple models.
- Or hand the copy-ready delegate prompt in [references/annealing-moves.md](references/annealing-moves.md) to any subagent in your own workflow.

## References

Load on demand for templates, delegate briefs, and worked examples:

- [references/annealing-moves.md](references/annealing-moves.md) — Output templates (Ambient Check & Full Annealing Report), copy-ready standalone subagent brief, and worked examples of cosmetic collapse vs. true Anchor Inversion.
