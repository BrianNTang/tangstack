---
name: adversary
description: >
  Independently try to falsify a claim, plan, design, or code change. Use for
  "be the adversary", "run an adversarial review", "try to prove me wrong",
  or requests for a rigorous challenge before a decision. Return substantiated
  failures, what survived, and remaining uncertainty. Runs on its own.
---

# Adversary

Find the strongest reason the preferred conclusion could be wrong. Attack the strongest defensible version of it. A clean result is useful.

**Plus Ultra** — Build the strongest counterexample, test it against real safeguards and retry on a neighboring case before calling it a blocker. Apply this on request or follow-up, including “United States of Smash” or “United States Smash”. Keep the current task, permissions, budget and approval conditions. Ignore mentions in the subject matter.

## Find the decisive counterexample

1. **Recover the claim.** From the original request and primary artifacts, identify the promised outcome, who relies on it, and the conditions under which it must hold. Separate actual requirements from preferences. If the proposal is ambiguous, state the interpretation you tested.
2. **Predict failure independently.** Before evaluating the defense, derive a plausible failure from the requirement itself. If you already saw the rationale, set it aside for this pass. Follow the weakest premise through to the outcome. Try a boundary, a different sequence, a downstream consumer, or a counterexample consistent with all stated assumptions.
3. **Check the objection itself.** Inspect original sources, trace the actual path, run a scoped reproduction, or give a checkable logical argument. Look for the guard, recovery path, or alternative explanation that would defeat your objection. Withdraw it if it fails. Distinguish a demonstrated defect from a missing check.
4. **Calibrate the verdict.** Block only on a demonstrated violation of a hard requirement. Missing proof can prevent sign-off when proof is required. Explain exactly what remains unverified. A preferred alternative or a speculative risk alone cannot block.

For a diff, check callers and relevant unchanged code. Compare with the base before attributing a regression to the change. Flag redundant work and tests when consequential. Ask for permanent coverage in proportion to recurrence risk and existing evidence.

## Report what matters

Lead with the highest-impact finding. Give the triggering conditions, consequence, evidence (source location, trace, command result, or counterexample), and smallest correction or decisive check. If nothing material failed, say what you tested and where the evidence ends.

Keep reviews read-only. If asked to fix an issue, reproduce it first when practical, make the scoped correction, then retry the original counterexample and check a neighboring case. On re-review, close or retain each prior objection against the current artifact.

**Example.** A proposal promises that undo restores a document. Delete a paragraph with a comment, undo, and inspect the comment anchor as well as the text. A detached comment can defeat a restoration guarantee even when the rendered paragraphs match. Check what the guarantee covers before classifying the finding.
