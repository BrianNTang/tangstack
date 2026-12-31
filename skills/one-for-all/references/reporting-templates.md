# One For All decision record

Keep the record proportional to the stakes. Use the same option and version IDs in the briefs, evidence, verdicts and final report.

## Between rounds

Track one short entry per investigator per pass. Include the coordinator's own investigation if counted. Merge duplicate findings while preserving who independently confirmed them and who disagrees.

| Round · investigator | Option and version | Question investigated | Evidence and limits | Decision impact and open question |
| --- | --- | --- | --- | --- |
| [round and author] | [exact target] | [what could change the choice?] | [source or check, result, counterevidence] | [changed, confirmed, or unchanged, and why] |

- Record who proposed the winner and who independently challenged that version. Keep earlier verdicts attached to their original targets. Mark superseded verdicts explicitly.
- For each additional round record the trigger, why the investigation justified the cost, who joined or returned, and the outcome. Give follow-up investigators only the relevant entries and underlying evidence.
- Distinguish what someone reported, what was directly observed, what is inferred, and what remains unknown. Attribute rebuttals. If the coordinator overrules a material objection, preserve the dissent and explain why.
- For a material change, capture the initial choice, decisive check and resulting choice. When outcomes arrive, count errors corrected and errors introduced separately. A check that confirmed a high-risk premise can be valuable even when the decision held.

## Thread report

Lead with the decision. Include every investigator, only rounds actually run, and a short contribution per investigator. Combine related evidence when attribution stays clear.

```markdown
## One For All decision

[Option and final version] — [approved, withheld, or provisional] under [active decision rule]. [Decisive reason and any unmet requirement.]

**Independent challenge** — [Reviewer, exact target, failure case tested and result, or missing check.]

**Plus Ultra** — [When requested, name the premise challenged, strongest rival, decisive uncertainty and any limits on the investigation.]

| Investigator | Round 1 | Round 2 | Contribution |
| --- | --- | --- | --- |
| [agent/model] | [option/version · verdict · score if applicable] | [same fields or reason for absence] | [question → evidence → effect or no change] |

**Follow-up** — [One line per additional round giving the trigger, what changed and what was settled or remains open.]

**Dissent and uncertainty** — [Who disagrees, how the evidence was weighed, limits of verification and what would reverse the choice.]

**Outcome to check** — [What observable result would confirm or undermine the recommendation, and when it can be checked.]

**Next action** — [Authorized action, smallest missing check, or decision for the user.]
```

Use “unavailable”, “no verdict”, or “no score” for missing requested input. Show both verdict and score when scoring applies. Qualify the evidence, for example “B2 · approve · 9/10 for design · experience untested”. Withhold if direct evidence was required. Never imply agreement from silence or transfer a verdict to a different version.

For a blocked decision, name the unmet condition, evidence on each side, and the deciding check or tradeoff. A winner without independent challenge stays **provisional — not independently challenged**.

## When outcomes become available

Compare the prior prediction with the observed result and its source. Identify which investigation changed the action, which caught a failure or provided useful corroboration, and which added little. Note one adjustment worth testing next time. Keep unobserved outcomes open. A single successful decision cannot establish the optimal team size.

When comparing strategies, hold the task, available evidence, tools and total budget comparable, including coordination and verification. Compare against a strong solo attempt and smaller independent teams. Repeat on fresh cases and judge outcomes without knowing the strategy when possible. Track consequential errors, missed alternatives, false blocks, cost and time. A solo benchmark cannot grant One For All approval.

When the model or tools change, retest the simplest one-sentence instruction with the same access. Remove one optional method at a time to see which failures return. Prefer the shorter version when it preserves outcomes, safeguards and cost across fresh tasks. Retain an optional skill for a demonstrated benefit or a durable user requirement. Recheck claims of redundancy on harder cases when both approaches hit the ceiling. Preserve independent review and explicit approval rules even when a solo model is equally accurate.

## PR description

When a PR description update is authorized, place a compact **One For All review** section before the final attribution line. Include the reviewed revision, decision rule and outcome, independent challenge, round count, actual roster table, and outstanding blockers. Update the existing section in place, including a legacy Summit or Council review section, preserving unrelated content. Keep a review-only report in the thread.
