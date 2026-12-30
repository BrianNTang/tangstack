# Council Reporting & Ledger Templates

Use these compact formats to keep multi-round deliberation transparent, auditable, and easy to scan.

---

## Internal Claim & Challenge Ledger (Between Rounds)

Pass this concise ledger to Round 2+ delegates so every agent can cross-examine peer claims without rereading full transcripts:

```markdown
### Claim & Challenge Ledger (After Round <R>)

| ID | Raised By (Role) | Severity / Type | Claim or Challenge | Coordinator Verification & Action |
| --- | --- | --- | --- | --- |
| A1 | <Model A> (Adversarial) | blocker | <file:line — concise issue> | Verified via <check/code>. Fixed in <file>. |
| A2 | <Model B> (Adversarial) | should | <file:line — concise issue> | Disputed: <file:line> already guards this via <evidence>. |
| N1 | <Model C> (Annealer) | anchor-inversion / cop-out | <timid assumption + proposed leap> | Adopted / Spiked / Hit proven wall: <evidence>. |
```

---

## Thread Report Template (Converged)

```markdown
## Council Result — <Converged | Deadlocked (Decision Needed)>

**Mode:** <Design / Exploration | Code / PR Review> | **Rounds:** <N> | **Outcome:** <Consensus reached / Target N/10 met / Escalated to user>

| Delegate | Role | Round 1 | Round 2 |
| --- | --- | --- | --- |
| <Model 1> | Adversarial Reviewer | <score or verdict> | <score or verdict> |
| <Model 2> | Adversarial Reviewer | <score or verdict> | <score or verdict> |
| <Model 3> | Annealer | <score or verdict> | <score or verdict> |

### What Survived Verification
- **Adversarial catches fixed:** <1-3 crisp bullets with `file:line` or architectural impact>
- **Annealer breakthroughs:** <local minima escaped, cop-outs refused, or simplifications unlocked>
- **Invalidated / declined claims:** <hallucinated findings, cross-examined refutations, or declined nits with 1-line rationale>

### Next Step
- <Proceeding with implementation / Ready to merge / Ready for your go-ahead>
```

*Scoring rule:* Write `no score` if a delegate omits a score—never invent or extrapolate one. If a single provider was used across all seats (harness fallback), add a 1-line note under the header.

---

## Deadlock Escalation Template (When Round Budget Exhausted Without Consensus)

Never fake agreement when hitting the round cap. Surface the irreducible tradeoff cleanly:

```markdown
## Council Deadlock — Your Call Needed

Reached round cap (<N> rounds) on a real tradeoff rather than a factual disagreement:

- **Adversarial position (<Models>):** <2-3 lines summarizing the verified risk/constraint + evidence>
- **Annealer position (<Model>):** <2-3 lines summarizing the bolder path + upside it unlocks>
- **What both agree on:** <verified shared ground>

**Decision:** Should we go with **Option A** (conservative/verified path), **Option B** (Annealer path + accept/mitigate X), or run a quick spike to test <specific unknown>?
```

---

## PR Description Table (When an Open PR Exists)

Edit the PR description (do **not** post a separate comment) and place this block directly before the final attribution line:

```markdown
## Council review

Rounds: <N>

| Delegate | Role | Round 1 | Round 2 |
| --- | --- | --- | --- |
| <Model 1> | Adversarial Reviewer | 7/10 | 9/10 |
| <Model 2> | Adversarial Reviewer | 8/10 | 10/10 |
| <Model 3> | Annealer | 7/10 | 9/10 |
```
