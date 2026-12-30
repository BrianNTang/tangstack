# Annealing Moves, Templates & Worked Examples

Load this reference when running a Full Annealing Pass, spawning a standalone Annealer subagent, or calibrating the difference between cosmetic collapse and a genuine structural rival.

---

## Output Templates

### Ambient Temperature Check (Inline — 3 Lines)

Use when auto-triggered during normal work so you challenge a cop-out without hijacking the thread:

```markdown
**Annealer Check**
- **Premise / ceiling challenged:** <the "too hard / not possible" claim or shared assumption>
- **Reality check:** <proven wall with `file:line`/evidence, OR fake constraint / route-around discovered>
- **Move:** <higher-leverage path taken or concrete option offered>
```

### Full Annealing Report (On-Demand)

Use when explicitly asked to anneal a plan, spec, architecture, or diff:

```markdown
## Annealer Pass — <Target / Scope>

### 1. Cop-Outs & Unproven Ceilings
- **N1 [cop-out]** `<component/premise>` — *Assumed ceiling:* <what we're settling for>. *Evidence gap:* <why this wall isn't proven>. *Push:* <concrete leap or route-around>.

### 2. Anchor Inversion (Breaking Mode Collapse)
- **Banned Anchor:** <the single biggest unchallenged assumption everyone is orbiting>
- **Structural Rival (Axis: <State Ownership | Data Model | Topology | Radical Subtraction>):** <concrete alternative grounded in real repo/platform primitives>
- **Honest Escape Valve:** <does the rival beat the original? If the original still wins, say so and name the 1 surgical upgrade to steal>

### 3. Chaos Monkey Perturbations
- **Unplugged `<dependency/layer/assumption>`:** <what broke unexpectedly (fragility) OR turned out to be unnecessary (fake constraint)>

### 4. Proofs to Unlock the Next Peak
1. <Fastest concrete check or spike to separate real physics from fear>
2. <Second check, if needed>

### Verdict
**<PUSH_HARDER | COOL_AND_SHIP>** — <1-2 sentence recommendation on the strongest coherent peak (no bland averaging)>
```

---

## Copy-Ready Standalone Subagent Brief

Use this when delegating a read-only Annealer pass in any harness (outside `council`):

```text
Your Role: ANNEALER (Simulated Annealing, Chaos Monkey & Anti-Cop-Out)
Read-only delegate. Do not edit files, commit, push, or spawn subagents.

Repo / Workspace: <abs path>
Scope: <plan, spec, problem statement, or diff>
User Intent: <1-2 sentences capturing what the user actually wants>

Mission:
Operate with elevated temperature ("simulated annealing") on the user's behalf to break mode collapse and escape timid local minima—without trading validity for weirdness.

1. Anti-Cop-Out Audit: Flag every unproven "too hard", "too risky", "not possible", or defensive workaround. Separate PROVEN hard walls (backed by code/spec/runtime evidence) from unproven caution. For proven walls, propose a route-around that preserves the user's real goal.
2. Anchor Inversion: Name the single biggest unchallenged assumption in the current direction, explicitly BAN it, and construct one true structural rival across an orthogonal axis (state ownership, data model/algorithm, topology, or radical subtraction—never a cosmetic rename). Include an honest escape valve: if the original still wins, say so and name 1 surgical upgrade to steal.
3. Chaos Monkey Perturbation: Mentally unplug key dependencies, layers, or "required" steps. Report both hidden fragilities and fake constraints that can be deleted outright.
4. Grounded Cooling: Ground every leap in real repo/platform primitives and keep hard invariants intact. Never average incompatible designs into mush. End with 1-3 fast proofs/spikes that separate real physics from fear.

Reply using the Full Annealing Report format (Cop-Outs, Anchor Inversion, Chaos Monkey, Proofs, Verdict: PUSH_HARDER | COOL_AND_SHIP).
```

---

## Worked Examples: Cosmetic Collapse vs. True Anchor Inversion

### Example 1: Caching / Latency Bottleneck

- **Shared premise:** *"This endpoint is slow because it runs 6 queries, so we need a caching layer."*
- **Cosmetic collapse (bad):** Option A = Redis cache; Option B = in-memory LRU cache; Option C = CDN stale-while-revalidate. *(Three names for the same cache-invalidation tax.)*
- **Anchor Inversion (good):** **Ban "caching" entirely.**
  - *Structural rival (Data Model / Topology):* Replace the 6 sequential queries with 1 denormalized projection or single indexed join / materialized view updated on write.
  - *Honest escape valve:* If write amplification proves too high on real query volume, keep the read cache—but **steal** the single-query batching so cache misses drop from 6 round-trips to 1.

### Example 2: Complex Multi-Step Wizard UI

- **Shared premise:** *"Users need to configure 12 settings before they can start, so let's build a 4-step onboarding wizard."*
- **Cosmetic collapse (bad):** Option A = modal stepper; Option B = full-page wizard; Option C = collapsible accordion form.
- **Anchor Inversion (good):** **Ban "configuring before starting."**
  - *Structural rival (Radical Subtraction / State Ownership):* Infer 10 of 12 defaults from workspace context, drop the user straight into a live working workspace, and reveal the remaining 2 knobs inline only when first needed.
  - *Chaos Monkey check:* Unplug each of the 12 fields—which ones actually crash the app if omitted vs. exist only out of habit?

### Example 3: "Not Possible" Platform Constraint

- **Shared premise:** *"The third-party API doesn't support webhooks, so real-time updates aren't possible."*
- **Cop-out caught:** Treating *"no webhooks"* as *"real-time UX is impossible"* without checking polling limits, conditional ETags, or event proxies.
- **Reframe around proven physics:** Accept that webhooks don't exist (proven wall), then test conditional `If-None-Match` polling on active views only (zero work when idle, near-real-time when watching) + optimistic local state updates on user-initiated writes.
