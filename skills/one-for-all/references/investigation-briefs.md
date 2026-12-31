# One For All investigation briefs

Give each agent the shared brief and a concrete question. Choose the work from the problem. There are no predefined seats. One For All works on its own.

## Independent investigation

> Independently pursue the strongest defensible outcome for [original objective]. Your starting question is [question whose answer could change the choice]. Follow a more consequential lead if the evidence warrants it, within [scope and resource limits].
>
> Requirements and evidence — [hard constraints, relevant materials and exact versions where applicable].
>
> Decision rule — [coordinator judgment, unanimity, or unanimity plus individual threshold N/10].
>
> Effort — [specific investigation or stress test required for this pass, within the shared budget].
>
> Work read-only. No workspace edits, external changes, PR comments or further delegation. Run permitted checks. If a test needs changes, describe the setup and what its results would establish.
>
> Report the question you tested, finding, supporting evidence, effect on the choice, and what could reverse it. Distinguish observed behavior, reported experience, inference and unknowns. Independent corroboration or no material change is a valid result.

## Choosing methods

Use any combination of methods, including approaches outside the catalog. When installed, these standalone skills can help an investigator:

- [Annealer](../../annealer/SKILL.md) searches for stronger alternatives at Maximum Effort by default. For Plus Ultra, ask it to find and close a gap between the original checks and the user’s goal.
- [Adversary](../../adversary/SKILL.md) constructs a consequential counterexample and checks whether safeguards defeat it.
- [Empiricist](../../empiricist/SKILL.md) finds an observation that distinguishes competing explanations.
- [Phenomenologist](../../phenomenologist/SKILL.md) reconstructs what a person could perceive, expect and control as an episode unfolds.

Start with the shortest brief that conveys the question, evidence and constraints. Load a method when its specific procedure or resource would change the work. Keep coordination instructions with the coordinator. Loading a skill creates no independence by itself. Preserve the assignment's read-only scope.

## Targeted follow-up

> Reassess [decision-changing question or missing review] against [current candidate, exact version, changed facts and strongest counterevidence]. Check what would distinguish the alternatives. Explain what changed or held up, and how it affects the recommendation.

For independent challenge, give a non-author the actual candidate and its requirements without the proponent's persuasive narrative. Ask for the strongest plausible failure, the check they performed, what defeated or confirmed the objection, and what remains untested. If their response introduces a new winner, get someone else to challenge it.

## Verdicts for all rounds

Request a separate **approve** or **withhold** verdict on each option and version actually reviewed. For a scored review or code/PR review, request the individual score out of 10 alongside the verdict. Ask for “no score” with a reason if unsupported. A discovery pass that did not see the winner cannot sign off on it. Supply the final version and collect any required reviews before approval.

Reserve blockers for demonstrated violations. Distinguish missing proof from a defect. Flag consequential redundant tests. Avoid penalizing a narrow change solely for lacking a permanent test when direct evidence suffices.

## Two examples of allocation

**A narrow decision.** The coordinator independently traces a formatter change against the specification. A separate investigator tries to break that exact change with unusual syntax. Both obtain decisive evidence. Stop if the applicable requirements are met. There is no need to fill other seats.

**A changing decision.** The team finds that “Saved” appears before a document survives a crash. One investigator proposes a durable local queue. A non-author tests that proposal by closing immediately and reopening offline. Recovery works, but a second device displays a stale version. Check what the promise covers. If cross-device recovery matters, investigate synchronization before approval. If the promise concerns local recovery alone, distinguish that limit in the recommendation. Challenge any revised winner independently.
