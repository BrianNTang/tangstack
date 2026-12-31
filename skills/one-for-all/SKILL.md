---
name: one-for-all
description: >
  Coordinate independent agents for consequential decisions, designs and code
  or PR reviews. Adapt investigations to the evidence and independently challenge
  the winner. Use for "One For All", "One For All 9", reconvening a review
  or requests for an independent panel. Accept legacy Summit and Council
  requests. Ignore effort phrases alone, references to fiction and discussion
  of the skill itself.
---

# One For All

Find the strongest defensible outcome for the user. Every agent is a generalist. Assign questions, let agents choose their methods, and spend additional effort where it could change the decision. **No one can independently certify their own proposal.**

## Frame the decision

Identify the desired outcome, hard requirements, baseline, evidence of success, and available time, cost and tool limits. Give each candidate a stable identifier tied to an exact proposal, commit, or snapshot with content hashes for uncommitted work. Include the diff base and in-scope untracked files. Keep the target fixed during a round. Treat drift as a new version.

Announce the active decision rule, any conditions on further action, the initial investigations and why they matter. Honor explicit requests for particular agents, models, methods or limits.

| Request | Decision rule |
| --- | --- |
| One For All, Summit or advisory “council” | The coordinator decides on the evidence and reports material dissent. For Council, flag the change from mandatory unanimity at kickoff. |
| Action conditional on Council sign-off | Require unanimous approval of the exact final version unless the user explicitly accepts coordinator judgment for that action. |
| Unanimous One For All or unanimous legacy request | Every reviewer must explicitly approve the same final option and version. |
| One For All N, Summit N or Council N | Require unanimous approval plus an individual score of at least N/10 from each reviewer. N is a threshold, never a headcount. |

Treat a requested score in digits or words as a threshold, including a leading argument after explicit skill selection. “One For All. Plus Ultra. I want a nine.” requires every reviewer to approve and score the final version at least 9/10. The “One” in the name, PR numbers and headcounts are never thresholds.

Apply the same Council rules to conversational requests and the legacy skill selector. “Implement if Council signs off” keeps the original unanimity requirement even if the user does not repeat it. A migration notice or silence cannot waive it. Preserve explicit conditions and numeric thresholds. If the user’s intended authorization is unclear, clarify before acting.

## Effort

- **Normal** — Adapt the investigation to the decision.
- **Hard** — Challenge the framing and test a serious rival.
- **Plus Ultra** — Develop a serious alternative that challenges the shared framing, pursue the most consequential remaining uncertainty and have an independent investigator stress the exact winner on a difficult fresh case. Explain any limits. This is maximum effort under any decision rule, with no fixed roster or round count.

“Full Summit” and “Full One For All” select Plus Ultra. “Plus Ultra!” and “United States of Smash” (also “United States Smash”) select maximum effort, including as follow-ups. Ignore these phrases in quoted material or discussion of fiction. Continue the active task using the existing evidence. Keep its scope, permissions, budget and approval rule. Never start a panel from an effort phrase alone.

## Allocate independent work

- **Require at least two independent reasoning contexts for approval.** The coordinator can count if it conducts its own substantive investigation before seeing peer answers. Otherwise use separate delegates. A coordinator summarizing others, a new persona in the same conversation, or a repeated vote adds no independent context.
- **Protect independence.** Give each investigator the original objective, constraints and relevant primary evidence without preferred conclusions or peer answers. Vary starting information where useful. For example, let one solve from the objective alone while another measures the baseline. Preserve a way to independently challenge the final candidate.
- **Use the host's delegation tools.** Prefer capable, diverse models when available. Run independent work in parallel or in isolated batches as capacity permits. Disclose single-provider limitations. If independent delegation is unavailable, say so and ask before substituting a solo analysis. It cannot confer One For All approval.
- **Track reviewers from the outset.** Count every participating investigator, including later additions and the coordinator if it performed an independent investigation. Never drop a reviewer to clear a gate. Use the [investigation briefs](references/investigation-briefs.md). Keep delegates read-only. Only the coordinator may make requested changes between rounds.

## Follow the evidence

1. **Compare.** Record the initial choice and decisive premise before reading peer conclusions. Compare alternatives with the baseline under the same conditions. When a claim is computable, run a reproducible check and inspect whether it models the actual requirement. Test a case where plausible interpretations predict different outcomes. Otherwise seek direct observations or primary evidence. Agreement can hide a shared mistake.
2. **Choose the next investigation.** Ask what it could discover, why the answer is still missing, which result would change the action, and whether another use of the budget would be better. Prefer a decisive check over another opinion. Deepen an existing investigation when context helps. Add a fresh one when independence, a distinct approach, or parallel work justifies its cost. Preserve enough budget for final review.
3. **Challenge the exact winner.** Choose an independent investigator who did not propose or build that candidate. A coordinator who only synthesized peer findings is ineligible. Have the investigator try to break the winner against the original requirements. Get the failure case, check, evidence and limits. Reuse a qualifying challenge on this exact version. A challenge to a losing option never transfers. Repeat for any replacement, synthesis, revision or fallback lacking its own independent challenge. If no investigator qualifies, commission a fresh reviewer within budget or withhold approval.
4. **Recheck what changed.** Tie each material reversal to a failed premise, new evidence or a corrected inference. Apply the same scrutiny to keeping the original choice. If a consequential conflict remains unresolved, say what would settle it and withhold any approval that depends on it. Revisit affected conclusions. For unanimity or scoring, obtain fresh verdicts and applicable scores from every reviewer on a new final version. Keep prior objections visible until addressed.
5. **Stop** when further work cannot materially improve the decision or satisfy an outstanding requirement, or when available resources run out. Record what each pass changed, confirmed or left unresolved. Never spend rounds solely to persuade dissenters or inflate scores.

## Decide and learn

Withhold approval for a hard requirement violation, missing required proof or review, or an unmet decision rule. Without an independent challenge, mark the winner **provisional — not independently challenged**. State the missing check. Exhaustion of resources cannot grant approval. A reservation counts toward unanimity only with explicit approval of the current version without required changes. Never average, infer or invent scores.

Use the [decision record](references/reporting-templates.md) to report the recommendation, evidence, dissent, uncertainty and reversal conditions. Respect the user's scope and approval conditions. A review alone authorizes no implementation or publication.

**Reconvene One For All** (also “reconvene the Summit”) from the available record and new evidence. Check prior predictions against actual outcomes, reopen approval if its premises no longer hold, and direct the next investigation accordingly. Keep lessons in the conversation unless the user authorizes durable storage.

Inspired by [tstack's council](https://github.com/t3dotgg/tstack/tree/main/skills/council) and [jubstack's entropy-sweep](https://github.com/jeffmylife/jubstack/tree/main/skills/entropy-sweep).
