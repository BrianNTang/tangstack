# Annealer examples and tools

## Following the same objective across turns

**Normal — “Fix the disappearing last edit when I save a draft.”** Reproduce the last edit followed immediately by Save. Compare the editor value, sent payload and reloaded draft. Test both a stale payload and a late response overwriting the screen. Delay the first autosave until after manual save returns to distinguish them.

**Hard — “Go harder.”** If reordering corrupts storage, ask what would make an older write impossible to commit. Compare server-enforced revisions with serializing client writes. A second tab can bypass a single tab's queue. Try both the original reproduction and an independent two-tab test.

**Plus Ultra — “Go harder” again.** Suppose rejecting stale writes still loses legitimate edits. Imagine there were no overwrites. Try an append-only edit history, then address its storage cost with periodic snapshots. Start again from a different premise. Could a single current revision plus an unsynced local draft preserve both versions without a full history? Replay overlapping offline edits and reconnect in reverse order. Check for silent loss and unnecessary conflicts before choosing. Keep the simpler fix if it passes.

**Already at Plus Ultra.** Look for an untested failure such as a crash mid-replay. If there's no credible gap, report what held up. Never add a new subsystem just to demonstrate effort.

These are conditional examples. Only claim checks that actually ran.

## Optimizing a prompt or skill

Pick representative requests, a known failure and a near miss that should stay outside scope. Hold out a fresh request when possible. Compare behavior on the same inputs and settings. More effort can buy more independent tests or a better evaluation, even when the winning prompt gets shorter.

For example, a triage prompt that blames every timeout on the database may improve when required to cite evidence. If that fails, remove the demand to name a cause. This initially loses useful diagnoses. Develop the alternative by locating the last known success and first failure, then restore direct diagnosis only where that evidence isolates a cause. Test on a confirmed database fault, a proxy timeout after a successful query and an incomplete trace. Check that an unrelated translation still works.

## Measured search

Use this only for a repeatable, comparable objective. The agent handles the setup. Never ask the user for numerical search settings.

1. Choose a meaningful unit from the task before searching. Convert all measurements to **higher is better** in those units. If a 20 ms change matters, use `-p95_ms / 20` with milliseconds or `-p95_seconds / 0.020` with seconds. For a fixed test set, one additional correct case can be one unit. Recheck noisy measurements. If the scale is arbitrary, use qualitative evidence instead.
2. Keep hard requirements outside the score. Exclude invalid candidates. Keep the strongest valid solution available while testing temporary setbacks. A promising change and its repair can be proposed together, even if an earlier isolated version was rejected.
3. Use [anneal.py](../scripts/anneal.py) from the skill folder when Python 3 is available. Each run replays the scores. Save the printed seed and numbered candidates. Append one new score at a time, including prior rejections. Build from `current` and protect `best`. On escalation, start a fresh search from the best verified result with the new effort and prior evidence. Never reinterpret old decisions under a new schedule.
4. Stop early when the outcome is verified. At the end, compare the best candidate to the baseline on fresh evidence. If the check fails, keep the strongest verified result and address the failure within scope.

The helper only decides which candidate to explore next. It does not generate solutions, evaluate them or certify completion. Without an executable random source, use the qualitative workflow in [SKILL.md](../SKILL.md).

### Illustrative replay

Suppose the baseline passes seven cases. Two alternatives tie, then a different approach passes six but enables a follow-up that passes nine. The numbers below are hypothetical.

```sh
python3 scripts/anneal.py hard 7 7 7 --seed 7
python3 scripts/anneal.py hard 7 7 7 6 --seed 7
python3 scripts/anneal.py hard 7 7 7 6 9 --seed 7
```

After the two ties, the helper suggests changing the premise. With this seed, #3 becomes current while #0 remains best. The follow-up #4 becomes best. For real work, omit the seed on the first call and reuse the generated seed thereafter.

### Internal policy

The [Metropolis rule](https://doi.org/10.1126/science.220.4598.671) accepts a loss of `d` units with probability `exp(-d/T)`. Improvements and ties advance current. Only a strict improvement replaces best. [Plum](https://arxiv.org/abs/2311.08364) explores related search methods for prompts.

Normal allows up to 10 proposals and hard allows 16. Both start at T = 1. Plus Ultra allows two 16-proposal passes starting at T = 4. Pass `plus-ultra` or quoted `"Plus Ultra"` to the helper. The old `max` argument replays the same schedule. These are internal ceilings. Stop early when the goal is verified.

Each pass explores for its first half. Two proposals without a new best quadruple the starting temperature until improvement or cooling. The second half cools geometrically from the starting temperature to 0.1, counting rejections too. At the end of proposal 16 on Plus Ultra, `current` resets to the overall `best`. Keep the seed and score history, change the premise for proposal 17 and start fresh with no stall penalty. A restart never discards the best result.

## Optional reporting

For a requested full Annealing Report, give the result and remaining risk first, then the premise challenged, the strongest rival, the decisive test and any unresolved proof. For a read-only delegate in an existing workflow, supply the objective, constraints, available evidence and effort along with this skill. Ask for verified findings separately from predictions. Ordinary replies need only the result and relevant evidence.
