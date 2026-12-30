---
name: council
description: >
  Multi-agent adversarial and simulated-annealing council for feature design, problem exploration,
  and code/PR reviews. Spawns parallel read-only delegates across distinct models/perspectives with
  mandatory role coverage (at least one Adversarial Reviewer to fact-check and falsify claims, and
  at least one Annealer to inject temperature/delusion, break local minima, refuse cop-outs, and
  drive hill-climbing), runs cross-examination rounds where agents verify and challenge each other,
  and gates the next step on converged consensus. Trigger whenever the user invokes "council", asks
  the council to take a look, says "council N" (e.g., "council 9" for a scored review), or wants
  multiple adversarial and exploratory perspectives before proceeding.
---

# Council

Convene a multi-agent panel that attacks a problem, design, or diff from opposing angles—combining **shift-left adversarial verification** with **Chaos Monkey / simulated-annealing ambition**—and only advances to the next step once the council converges.

Inspired by [`tstack`'s `council`](https://github.com/t3dotgg/tstack/tree/main/skills/council) and [`jubstack`'s `entropy-sweep`](https://github.com/jeffmylife/jubstack/tree/main/skills/entropy-sweep), extended with mandatory opposing roles, anchor inversion, and cross-examination so agents both **fact-check each other** and **break out of mode collapse and timid local minima**.

## Core Roles (Mandatory Coverage)

Every council invocation has **two core roles**. **At least one agent must fill every core role on every run—no exceptions.**

| Role | Mandate | What It Prevents |
| --- | --- | --- |
| **Adversarial Reviewer** *(Falsifier & Fact-Checker)* | Verify every claim against real code, specs, and evidence. Hunt bugs, flawed premises, broken invariants, and hidden blast radius. In Round 2+, **fact-check and try to invalidate other agents' claims** (both peer Adversaries and the Annealer). | Hallucinated findings, unverified assumptions, subtle bugs, hand-waved architecture, and premature sign-off. |
| **Annealer** *(Simulated Annealing, Chaos Monkey & Delusion)* | Inject temperature / controlled "delusion" to bounce hill-climbing out of safe local minima toward the global peak. Speak on the user's behalf when exploring what's possible. Refuse timid cop-outs (*"too hard"*, *"not possible"*, *"too risky"*), spot **cosmetic collapse** (different names hiding the same mechanism or shared assumption), run **Anchor Inversion** (name and ban the unchallenged premise to force a true structural rival), and yank dependencies to test fragility. | Agent apprehension, mode collapse, unchallenged shared assumptions, and settling for mediocre local optima. |

**Productive tension is the point:**
- The **Annealer** raises temperature, pushes ambition, and refuses unverified ceilings—but must hand concrete hypotheses to the council rather than hallucinating APIs or ignoring *proven* hard walls. When an Adversary proves a real constraint, the Annealer reframes to route around it instead of giving up.
- The **Adversarial Reviewers** enforce ground truth and shift-left rigor—but may not block ideas with vague FUD. Every rejection or blocker requires concrete evidence (`file:line`, repro, command output, or explicit counterexample).

## Seating & Permutations

- **Minimum size:** `max(3, number of active roles)` independent read-only delegates.
- **Default 3-seat roster:** **2 Adversarial Reviewers + 1 Annealer** — gives you two independent skeptics that cross-verify each other plus one Annealer preventing timid convergence.
- **Exploratory / Unsticking 3-seat roster** (use when the user is brainstorming, testing *"is this possible?"*, or pushing past apprehensive agents): **1 Adversarial Reviewer + 2 Annealers** (or keep 2+1 if correctness/safety risk is high).
- **Custom & larger rosters (4+ seats):** Honor user overrides (e.g., *"council with 4 agents"*, *"add a security lens"*) as long as every core role still has ≥ 1 seat. Optional focus lenses for extra seats are documented in [references/role-briefs.md](references/role-briefs.md).
- **Model diversity:** Run flagship models from **different providers at high reasoning effort** (e.g., Claude Opus, GPT/Codex, Gemini Pro, or whichever models the user names). Spread roles across providers—never put all Adversarial seats on the same provider when multiple providers are available.

### Harness Portability

- **Multi-provider harnesses** (e.g., T3 Code via `delegate_task`, or harnesses with cross-provider subagents): Discover available models first (e.g., `orchestrator_capabilities`), then launch all delegates in parallel as read-only tasks across distinct providers.
- **Single-provider / native subagent harnesses:** Launch parallel read-only subagents with distinct role briefs and distinct analytical angles (e.g., *Correctness & Edge Cases* vs. *Architecture & Invariants* for the two Adversaries). Note in the report that a single provider was used.
- **No subagent support:** Tell the user that true isolated multi-agent review is unavailable in this environment, and ask before falling back to a structured single-agent multi-perspective pass.

## Modes

Pick the mode from the task (or combine them if the user asks to review both a plan and prototype code):

| Mode | When to Use | Convergence Bar |
| --- | --- | --- |
| **Design / Feature / Exploration** *(Shift Left)* | Evaluating an idea, spec, architecture, or *"can we actually build X?"* question before writing code. | All seated delegates agree on a clear direction, verified feasibility, and open risks—no unexamined cop-outs and no unverified leaps. |
| **Code / PR Review** | Reviewing uncommitted changes, a branch diff, or an open PR. Supports **`council N`** (e.g., `council 9` = target score `N/10` from every delegate). | Zero unresolved verified blockers; every delegate signs off (and hits `≥ N/10` when a target score is given). |

## Running the Council

### Step 0: Pre-Council Prep

1. **Frame the scope & intent:** State the user's goal in 1–2 sentences and define exact scope (problem statement / spec / files, or branch diff from merge-base plus untracked files).
2. **Code review hygiene first:** Before auditing code or a PR, address outstanding PR comments, fix known issues, and run relevant checks (skip fixes to code that is being replaced).
3. **Announce the seating (briefly):** Note the roster (e.g., Model A = Adversarial Reviewer, Model B = Adversarial Reviewer, Model C = Annealer) and target bar (consensus or `N/10`).

### Step 1: Round 1 — Independent Swarm (Blind)

- Launch all delegates **in parallel** as **read-only** agents (no editing, committing, pushing, PR commenting, or spawning subagents).
- **Cold packet in Round 1:** Give delegates the concrete artifact, exact paths/checks, and user intent—strip out persuasive framing or hints about what you hope they conclude so they stay genuinely independent.
- Give every delegate the same factual context plus its role brief from [references/role-briefs.md](references/role-briefs.md).
- For code reviews or `council N`, ask each delegate for a **score out of 10** and instruct them to:
  - Flag low-value or redundant tests.
  - Not deduct points for missing permanent tests on narrow fixes or UI polish when proof is provided.
- **Do not edit files until all delegates finish the round.** As results arrive, independently verify each delegate's factual claims against the actual code or run targeted checks.

### Step 2: Synthesize & Act Between Rounds

1. **Build the Claim & Challenge Ledger:** Tag Adversarial findings (`A1`, `A2`, ...) and Annealer challenges (`N1`, `N2`, ...), noting what you verified or disproved against the codebase.
2. **Resolve verified issues & guard against bland averaging:**
   - Fix real bugs / refine the design for verified Adversarial blockers. Reject risk-averse taste overreach or conservative FUD explicitly with evidence rather than diluting the core vision.
   - Adopt or prototype high-leverage Annealer leaps that survive verification—and if the council is trapped in a shared assumption, apply **Anchor Inversion** (ban the shared premise for one rival pass, with an *honest escape valve* if the original still wins).
   - **Never average incompatible designs** into a watered-down compromise; instead, pick the strongest coherent direction and **steal surgical upgrades** from rival proposals (parking alternate bets separately).
3. **Fight scope creep (strict guardrail):** Never add low-value tests, speculative abstractions, or busywork helpers just to chase nits or bump a score. If a code/PR diff starts growing meaningfully from review changes, **stop immediately and check with the user**.

### Step 3: Round 2+ — Cross-Examination & Convergence

Skip straight to Reporting only if Round 1 already achieved full consensus with zero verified blockers and zero unresolved Annealer challenges. Otherwise, run a fresh round:

- Pass each delegate: (a) the updated design/diff, (b) the Claim & Challenge Ledger from the prior round, and (c) what you changed or disputed with evidence.
- **Cross-examination mandate:**
  - **Adversarial Reviewers** must audit the changes, mark prior items `resolved` or `still open`, **fact-check and try to invalidate other delegates' remaining claims**, and stress-test any accepted Annealer proposals.
  - **Annealer** must audit whether the revisions **copped out** into a safe local minimum, challenge any unproven *"impossible"* claims from Adversaries, and confirm whether the solution still reaches for the real peak.
- Repeat until every delegate converges (approves / reaches `N/10`), up to **3 rounds** by default (up to **5 rounds** for high-stakes architecture, security, concurrency, or when the user asks).

### Step 4: Convergence Gate & Deadlock Handling

- **Converged:** Proceed to the next step (implementation, commit, PR, etc.) if the user asked you to continue after council sign-off; otherwise present the converged plan/review and confirm next action.
- **Deadlock / Round Budget Hit:** Hitting the round cap is **not** approval. Never fabricate consensus. Summarize each side's verified evidence in 2–4 crisp lines (what the Adversaries proved vs. what the Annealer is pushing for) and hand the decision to the user.

## Reporting

Report the council results in the thread using the templates in [references/reporting-templates.md](references/reporting-templates.md):
- **Roster & Rounds Table:** Model/agent, role (`Adversarial Reviewer` / `Annealer`), and per-round verdict or score (`X/10`). Write `no score` if a delegate omits one—**never invent a score**.
- **Verified Findings & Resolved Challenges:** What survived fact-checking, what was invalidated (and why), and what local-minimum breakthroughs came from the Annealer.
- **PR Description Update (if a PR is open):** Edit the PR description (do **not** post a comment) to place the compact Council Review table directly before the final attribution line:

```markdown
## Council review

Rounds: 2

| Delegate | Role | Round 1 | Round 2 |
| --- | --- | --- | --- |
| Claude Opus | Adversarial Reviewer | 7/10 | 9/10 |
| GPT Sol | Adversarial Reviewer | 8/10 | 10/10 |
| Gemini Pro | Annealer | 7/10 | 9/10 |
```

## References

Load on demand when running a council session:

- [references/role-briefs.md](references/role-briefs.md) — Copy-ready Round 1 and Round 2+ prompts for `Adversarial Reviewer`, `Annealer`, and optional specialist lenses.
- [references/reporting-templates.md](references/reporting-templates.md) — Thread summary format, Claim & Challenge Ledger, deadlock escalation shape, and PR table template.
