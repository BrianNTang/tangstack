# Nightly Skill Review

A maintainer playbook for reviewing daily T3 Code work across **all active projects on this machine and every reachable linked T3 environment** and surfacing high-signal opportunities to **update**, **add**, **consolidate**, or **delete** skills in `tangstack`—without overfitting to single threads or chasing red herrings.

## Core Principles

1. **Report-only.** Never edit `skills/`, `README.md`, manifests, or git history during a nightly run. Only update the gitignored local ledger under `skill-review/` and post a digest for review.
2. **Keep private work local.** All raw thread observations, links, and project notes live in `skill-review/` (gitignored, like `benchmarks/`). Never copy private or work project details into tracked `tangstack` files.
3. **Separate observation from action.** A first sighting opens a `watching` hypothesis; it never triggers a skill-edit proposal on its own. The only exception is an objective bug (broken path/reference, direct contradiction inside a `SKILL.md`, or a severe safety/data-loss defect).
4. **Prevent replay bias.** Never write a patch tailored to make one past thread succeed on replay. Every promoted proposal must state a general principle and include a fresh transfer scenario in a different domain, following [review-replay.md](./review-replay.md).
5. **Subtract before adding.** When an agent ignores an existing rule (`adherence-failure`), adding more instructions usually worsens compliance. Prefer clarifying, re-anchoring, consolidating, or removing text over appending rules.
6. **Keep quiet nights quiet.** If nothing crosses the promotion bar, emit a 3–5 line heartbeat rather than manufacturing suggestions.

---

## Local Ledger (`skill-review/`, gitignored)

All persistent state lives in `skill-review/`:

- `skill-review/state.json` — per-environment scan watermarks, per-thread incremental read cursors, rolling 90-day skill telemetry, and review metadata.
- `skill-review/hypotheses.json` — tracked hypotheses across their lifecycle (`watching` → `corroborated` → `ready` → `implemented` / `dismissed` / `expired`).
- `skill-review/digests/YYYY-MM-DD.md` — archive of each nightly digest.

### `state.json` Schema

```json
{
  "version": 2,
  "lastRunAt": null,
  "lastRollupAt": null,
  "reviewThreadId": null,
  "excludedEnvironmentIds": [],
  "excludedProjectIds": [],
  "environments": {
    "<environmentId>": {
      "label": "Machine label",
      "isLocal": true,
      "lastRunAt": null,
      "lastStatus": "reachable | unreachable | expired",
      "threads": {
        "<threadId>": {
          "title": "...",
          "projectId": "...",
          "lastUpdatedAt": "ISO-8601",
          "lastPosition": 0,
          "skillsUsed": []
        }
      }
    }
  },
  "skillTelemetry": {
    "<skillName>": {
      "events": [
        {
          "date": "YYYY-MM-DD",
          "environmentId": "...",
          "threadId": "...",
          "projectId": "...",
          "outcome": "smooth | friction | overspend | trigger_miss | false_trigger"
        }
      ]
    }
  }
}
```

Prune telemetry `events` older than 90 days on each run so `state.json` stays small.

### `hypotheses.json` Schema

```json
{
  "version": 2,
  "items": [
    {
      "slug": "short-descriptive-slug",
      "title": "Human-readable title used in digests",
      "actionType": "update | create | consolidate | delete | project-rule | usage-tip",
      "target": "skill-name or proposed-name or project-title",
      "status": "watching | corroborated | ready | implemented | dismissed | expired",
      "rootCause": "skill-defect | adherence-failure | trigger-mismatch | user-usage | project-local | model-tool-limit | one-off",
      "summary": "Abstract pattern statement without naming specific threads.",
      "falsificationCheck": "What future observation would confirm vs. disconfirm this.",
      "firstSeenAt": "ISO-8601",
      "lastSeenAt": "ISO-8601",
      "evidence": [
        {
          "date": "YYYY-MM-DD",
          "environmentId": "...",
          "environmentLabel": "...",
          "threadId": "...",
          "threadLink": "[Title](t3-thread://...)",
          "projectId": "...",
          "projectTitle": "...",
          "model": "...",
          "note": "Concise factual observation."
        }
      ],
      "disconfirmingEvidence": [
        {
          "date": "YYYY-MM-DD",
          "environmentId": "...",
          "threadId": "...",
          "threadLink": "[Title](t3-thread://...)",
          "note": "Healthy run where the skill worked without this issue."
        }
      ],
      "proposal": null,
      "resolutionNote": null
    }
  ]
}
```

When `status` reaches `ready`, populate `proposal`:

```json
{
  "abstractPrinciple": "General rule or gap, independent of triggering threads.",
  "minimalChange": "Concrete diff sketch or skill outline.",
  "subtractionCheck": "Whether removing/clarifying existing text works instead of adding lines.",
  "regressionRisk": "Impact on recorded healthy runs and how it is avoided.",
  "transferTestCase": "A novel scenario in a different domain/project to validate generalization."
}
```

---

## Nightly Run Procedure

### Step 0: Sync User Feedback and Current Catalog

1. Read `skill-review/state.json` and `skill-review/hypotheses.json`. Initialize them if missing.
2. Identify this rolling review thread (`currentThreadId` from local `t3_thread_list`) and store it in `state.reviewThreadId` so it is excluded from work-thread scanning.
3. If `state.lastRunAt` is non-null, call `t3_thread_read` on `reviewThreadId` (`view: "messages"`) to check for any **user replies** posted since `lastRunAt` (natural-language feedback such as *"skip the long-thread watch"*, *"go ahead with the domain-bridge change"*, *"stop scanning project X"*, or *"ignore my work laptop"*). Match replies semantically to the ledger items and apply those updates before scanning.
4. Read YAML frontmatter from every `skills/*/SKILL.md` to get the active skill list and trigger descriptions. Read full `SKILL.md` contents only for skills invoked in today's threads or under active investigation.

### Step 1: Discover Environments and Changed Threads

1. Call `t3_environment_links` to enumerate the local environment (`environmentId`) plus all linked environments (`links[]`).
2. Skip any environment in `state.excludedEnvironmentIds`.
3. For any linked environment whose status is **not** `reachable` (e.g., sleeping/offline or `expired`):
   - Record its `lastStatus` in `state.environments[envId]`, **do NOT advance its `lastRunAt` watermark**, and note it in the digest so it automatically catches up on the next night it is online (or flags an expired link for re-linking).
4. For the local environment (omit `environmentId`) and each `reachable` linked environment (pass `environmentId`):
   - Call `t3_project_list` and build a map of active projects (skip projects with `archivedAt != null` or listed in `state.excludedProjectIds`).
   - Compute `cutoff`: `state.environments[envId].lastRunAt` if set, otherwise `now - 24 hours` (never backfill entire history on the first scan of a newly linked machine).
   - Call `t3_thread_list(allProjects: true, excludeLocalSubagents: true, limit: 50)` (with `environmentId` for remote machines). Paginate via `cursor` only while threads have `updatedAt > cutoff`.
   - Keep threads that:
     - belong to an active, non-excluded project,
     - are not `state.reviewThreadId` (on the local environment),
     - have `updatedAt > recorded.lastUpdatedAt` (or have never been seen), and
     - have at least 3 items (unless `status` is `failed` or `interrupted` with user messages).
5. If more than 25 threads changed across all environments in one night, prioritize threads with user follow-ups, failures, or skill mentions, and leave unread threads out of `environments[envId].threads` so the next run picks them up cleanly.

### Step 2: Incrementally Read and Diagnose

For each changed thread (passing `environmentId` for remote environments):

1. Call `t3_thread_read(threadId, view: "messages", afterPosition: recorded.lastPosition ?? -1, maxCharsPerItem: 4000, limit: 50)`. Paginate using `afterPosition: nextPosition` while `hasMore` is true. For very long threads (>150 new items), focus on user messages, skill invocations, redirects, and final outcomes.
2. Only call `t3_thread_read(..., view: "activity")` on a narrow window when you need to verify whether a `SKILL.md` was actually loaded or which subagents ran.
3. Update `state.environments[envId].threads[threadId]` with the latest `updatedAt`, highest seen `position`, and detected `skillsUsed`. (If a thread is still `running`, storing the highest read `position` ensures the next run seamlessly reads the rest of its turns.)
4. Record **both friction and smooth runs** in `state.skillTelemetry` (a denominator of healthy runs is required to judge whether an issue is systemic or rare).

Evaluate each thread through four diagnostic lenses:

| Lens | What to look for |
| --- | --- |
| **A. Skill follow-up audit** *(Update / Clarify / Usage Tip)* | After a `tangstack` skill ran (or was named), did the user redirect, re-constrain, or re-explain in later turns (including next-day follow-ups)? Did the agent ignore a rule already in `SKILL.md` (`adherence-failure`)? Did it overspend without changing the decision? Did a skill fire falsely or fail to fire when named/needed (`trigger-mismatch`)? Or did the skill work as designed while the user prompt/expectation mismatched (`user-usage`)? |
| **B. Non-skill recurring friction** *(Create / Project Rule)* | Repeated manual steering corrections ("don't do X", "check Y first") → candidate for `principle-<name>`. Repeated multi-step manual choreography → candidate for a workflow skill. Repo-specific conventions → `project-rule` (suggest for that repo's `AGENTS.md`, not `tangstack`). |
| **C. Overlap & boundary friction** *(Consolidate)* | Two skills repeatedly confused, co-invoked for the same job, or one skill only ever used inside another. |
| **D. Utilization & dead weight** *(Delete / Prune)* | Track rolling 30/60-day invocations per skill across all environments. When a skill has zero usage over 30+ days, check whether threads *needed* it but missed its triggers (`trigger-mismatch`) vs. whether it is genuinely unused (`delete` candidate). When a skill accumulates `adherence-failure` events, consider pruning/simplifying it. Also notice if a linked machine is running an outdated `tangstack` checkout. |

### Step 3: Mandatory Root-Cause Attribution

Tag every logged observation with one primary root cause:

- `skill-defect` — the skill steered the agent wrong, omitted a critical invariant, or contained conflicting rules.
- `adherence-failure` — the rule already exists in `SKILL.md`, but the agent ignored it (fix by shortening/re-anchoring, not adding paragraphs).
- `trigger-mismatch` — false trigger or missed trigger relative to `description`.
- `user-usage` — skill behaved as documented; user prompt or skill selection mismatched (surface as a `usage-tip`, not a skill edit).
- `project-local` — convention or safeguard specific to one repository (route to `project-rule` for that repo's `AGENTS.md`).
- `model-tool-limit` — model capability or harness/tool limitation not meaningfully fixable by skill prose.
- `one-off` — idiosyncratic context with no general lesson (do not create a hypothesis).

Only `skill-defect`, `adherence-failure`, and `trigger-mismatch` may promote to a `tangstack` skill edit.

### Step 4: Hypothesis Lifecycle & Promotion Gates

1. **Deduplicate first.** Match new observations against existing `hypotheses.json` items (including `dismissed` items—never re-propose a dismissed hypothesis unless materially new evidence invalidates the dismissal reason).
2. **Count independent occurrences only.** Multiple turns in the same thread count as **1** occurrence. Separate threads working on the same immediate incident count as 1 unless they demonstrate distinct tasks or days.
3. **Decay stale watches.** Any `watching` item with no new sighting in **21 days** transitions to `expired`.
4. **Promotion thresholds:**
   - **Update existing skill:** ≥2 independent threads (exception: 1 thread allowed *only* for an objective bug—broken reference, direct contradiction, or severe safety/data-loss defect).
   - **Create new skill:** ≥2 independent threads spanning **≥2 distinct projects** (cross-machine corroboration is especially strong evidence). Single-project patterns become `project-rule` instead.
   - **Consolidate / Delete skill:** ≥30 days of telemetry (or ≥3 independent overlap threads), explicitly separating *unused-irrelevant* from *missed-trigger*.
5. **Four gates required before marking `status: "ready"`:**
   - **De-replay / abstraction:** State the general failure mode and fix without referring to the triggering threads.
   - **Subtraction-first:** Confirm whether clarifying, re-anchoring, or removing instructions solves it better than adding text.
   - **Healthy-run regression check:** Compare against recorded smooth runs (`disconfirmingEvidence`) to ensure the change won't slow down or misfire on normal work.
   - **Fresh transfer test:** Write one concrete test scenario in an unrelated domain/project (per [review-replay.md](./review-replay.md)) to validate transfer before merging.

---

## Digest Format

Save each digest to `skill-review/digests/YYYY-MM-DD.md` and post it verbatim in the T3 thread. Always cite threads using the exact `link` returned by `t3_thread_read` (`[Title](t3-thread://...)`). **Never expose internal slugs, numbers, or ticket codes** (like `H-001`)—refer to every item by its plain human title so the user can reply naturally.

### Quiet Night (0 `ready` proposals, 0 notable usage/project tips)

Keep it to 3–5 lines:

```markdown
**Nightly Skill Review — YYYY-MM-DD**
Environments: E/T reachable (note any unreachable/expired).
Scanned N threads across P active projects (M skill runs, K smooth / F friction).
Ledger: X watching · Y corroborated · 0 ready proposals.
Notable changes: none (or 1-line summary of newly logged watches).
```

### Actionable Night

Include only the sections that have real content:

1. **Heartbeat** — 1–2 lines with environment reachability, scan counts, and ledger totals.
2. **Ready Proposals** — for each `ready` item: plain title + action (`Update` / `Create` / `Consolidate` / `Delete`), target, independent evidence links, disconfirming/healthy runs checked, abstract principle, minimal proposed change (noting subtraction check), and fresh transfer test case. Keep follow-up effortless—no command syntax or IDs needed.
3. **Usage & Project Notes** — kept strictly separate from `tangstack` edits (`usage-tip` for craft/invocation tips, `project-rule` for single-repo `AGENTS.md` suggestions, or environment sync/link alerts).
4. **Watching & Corroborated Movers** — 1 line per hypothesis newly opened, updated, or promoted to `corroborated` tonight.
5. **Weekly Skill Health Rollup** *(only when `lastRollupAt` is null or ≥7 days old)* — compact table of rolling 30-day usage across all environments, friction rate, missed-trigger count, and any delete/consolidate watch flags per skill.
