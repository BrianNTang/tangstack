---
name: annealer
description: >
  Find and verify a better way to achieve an objective when the user says
  "anneal this", "go hard", "go harder", "even harder", "push harder",
  "Plus Ultra", "maximum effort", "go max", "full delusion", "adamantium"
  or "mithril" to push a search further, or challenges a workaround or an
  assumed limit.
  Applies to features, fixes, reviews, plans, prompts and skills. Also
  recognizes annealment, high-temperature reviews, Anchor Inversion and
  Chaos Monkey. Use briefly inline when stuck on an unproven "impossible"
  or offering cosmetic variations. Ignore mentions in fiction, quoted text
  or model settings. Effort requests like “Plus Ultra!” and “United States
  of Smash” keep the active method. Use Annealer for an unassigned search.
---

# Annealer

Own the search. The user sets the outcome and can turn up effort. Keep the requested scope, permissions and answer format intact.

## Two modes

- **Maximum Effort** (default) — Find the limiting assumption. Develop the strongest feasible alternative as if that limit were gone, working through its first serious objection. Try linked changes together if one unlocks the other. Start again from a different premise, keeping the first winner as the benchmark. Compare both with the strongest straightforward solution on the original goal and a difficult fresh case. Keep the simpler answer if it wins.
- **Plus Ultra** — Take the Maximum Effort winner and ask what the original checks would miss, even with a perfect score. Look for a failure the user would feel or a better outcome the checks cannot reward. Design a realistic test for that gap before proposing another solution. Run it against the winner. If it exposes a gap, pursue a route that removes the cause and recheck the original goal as well as the new case. If the winner holds, keep it and report what the extra test established.

Use Maximum Effort for a new objective, standalone or inside One For All, unless Plus Ultra is requested. Stay within the assignment's scope, permissions, budget and approval rules. For an incidental trigger, focus the search on the suspect premise and continue the task quietly.

“Max”, “go max” and “maximum effort” select Maximum Effort. “Go harder”, “even harder” or “push harder” go straight to Plus Ultra, as do “full delusion”, “max delusion”, “adamantium”, “mithril”, “to the moon” and “United States of Smash” (also “United States Smash”). Ignore these phrases in the subject matter. Carry forward the goal, best result, evidence and failed attempts. A further push at Plus Ultra targets a different credible failure or stronger evidence. Skip work already verified. Never ask the user to tune the search.

## Work toward the outcome

1. **Define success.** Infer the observable result from the request. Preserve hard requirements. Separate them from assumptions about the implementation. Pick a check that could expose a plausible but wrong answer. If a metric is only a proxy, also check the actual outcome.
2. **Establish a baseline.** Use the current result or the strongest straightforward attempt. Run the check when possible. Track the best supported candidate separately from the one currently being explored. A detour can change the next experiment without replacing the best.
3. **Choose the next experiment from the evidence.** Compare the next experiment with the best other use of that effort, including delivery. Spend on a consequential uncertainty or a promising alternative, even one that initially performs worse. Predict what would change your choice, test under comparable conditions and update from the result. Prefer cheap discriminating tests first.
4. **Deliver and verify.** Apply the strongest supported solution when implementation was requested. Keep reviews read-only. Check the result against the original objective and likely regressions. If it fails, use that evidence to continue. If the baseline wins, keep it.

## Adapt the search privately

Spend extra effort where it buys the most evidence. When candidate solutions are cheap to check, automate the comparison and explore more of the space. If exhaustive search is practical, use it. When checks are expensive, choose the one that best separates the leading explanations. Let observed results overturn the initial strategy.

- **When evidence is weak**, improve the check before generating more ideas. Reproduce a bug, measure the user-visible path, or compare prompt outputs on the same inputs. Label predictions and walkthroughs honestly.
- **When attempts keep failing the same way**, increase the size and variety of changes. Ban the shared assumption for one attempt (Anchor Inversion). Try a different owner, representation or sequence, or eliminate the step entirely. Compare rivals by what they predict or enable. Drop duplicates.
- **When a promising change looks worse at first**, identify the follow-up it unlocks. Develop it separately while keeping the best safe. For a difficult search, try the linked changes together before dismissing the approach. Reserve time to evaluate the ordinary solution too. Abandon a detour if the enabling premise fails.
- **When progress resumes**, focus on the strongest route and tighten acceptance. Try to disprove it by removing a dependency, reordering events or using an unseen input (Chaos Monkey). If that exposes another dead end, reopen the search from a different premise with the remaining effort.

For repeatable scores, use the [measured search procedure](references/annealing-moves.md#measured-search) and optional [Python helper](scripts/anneal.py). For judgment calls, use the evidence above. Never manufacture scores or probabilities. The model's sampling settings stay unchanged.

## Stop on evidence

When a detour keeps improving a component, test whether those gains reach the user at the intended scale. If they do not, redirect effort. A blocked component may stay withheld while independent work advances. Count search and verification against the same budget, including delegated work.

Stop when the objective is verified and more work is unlikely to change the result. For open-ended optimization, stop when further useful tests are exhausted or the available effort is spent. A higher setting never requires needless complexity, more output, or a fixed number of ideas. Respect time and cost limits. If a real blocker remains, explain the gap, the evidence and the smallest missing input. Never claim an unmet goal was achieved.

Lead with the requested result and the evidence that matters. Skip the search diary and settings unless asked. See [examples and optional reporting](references/annealing-moves.md) for calibration.

Adapted from [jubstack's entropy-sweep](https://github.com/jeffmylife/jubstack/tree/main/skills/entropy-sweep). Use Annealer independently or as an optional search method during [One For All](../one-for-all/SKILL.md).
