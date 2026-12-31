"""Replay a measured search in meaningful score units. Higher is better."""

import argparse
import math
import random
import secrets

PASS_LENGTH = 16
BUDGETS = {"max": 2 * PASS_LENGTH, "plus-ultra": 3 * PASS_LENGTH}
ALIASES = {
    "maximum-effort": "max",
    "go-max": "max",
    "go-harder": "plus-ultra",
    "even-harder": "plus-ultra",
    "push-harder": "plus-ultra",
    "full-delusion": "plus-ultra",
    "max-delusion": "plus-ultra",
    "adamantium": "plus-ultra",
    "mithril": "plus-ultra",
    "to-the-moon": "plus-ultra",
    "united-states-of-smash": "plus-ultra",
    "united-states-smash": "plus-ultra",
}


def effort_name(value):
    name = "-".join(value.strip().lower().rstrip("!").split())
    return ALIASES.get(name, name)


def temperature(step, stalled):
    """Explore until halfway through a pass, then cool geometrically to 0.1."""
    start = 4.0
    halfway = PASS_LENGTH // 2
    if step <= halfway:
        return start * (4.0 if stalled >= 2 else 1.0)
    return start * (0.1 / start) ** ((step - halfway) / (PASS_LENGTH - halfway))


def replay(effort, scores, seed):
    effort = effort_name(effort)
    budget = BUDGETS[effort]
    if not 1 <= len(scores) <= budget + 1:
        raise ValueError(f"provide a baseline and at most {budget} proposals")
    if not all(map(math.isfinite, scores)):
        raise ValueError("scores must be finite")

    rng = random.Random(seed)
    current = best = 0
    for step, score in enumerate(scores[1:], 1):
        # Each pass starts from the best result with a fresh stall count.
        offset = (step - 1) // PASS_LENGTH * PASS_LENGTH
        stalled = step - 1 - max(best, offset)
        temp = temperature(step - offset, stalled)
        delta = score - scores[current]
        probability = math.exp(min(0.0, delta) / temp)
        draw = rng.random()
        accepted = draw < probability
        if accepted:
            current = step
            if score > scores[best]:
                best = step
        if step % PASS_LENGTH == 0 and step < budget:
            current = best
        yield step, temp, probability, draw, accepted, current, best


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        usage="%(prog)s [max|plus-ultra] baseline proposal [proposal ...] [--seed SEED]",
    )
    parser.add_argument(
        "inputs", nargs="+", help="optional effort (default max), baseline and proposals in evaluation order",
    )
    parser.add_argument("--seed", type=int, help="reuse the first seed for each new step")
    args = parser.parse_args()
    effort = effort_name(args.inputs[0])
    if effort in BUDGETS:
        args.inputs.pop(0)
    else:
        effort = "max"
    try:
        scores = list(map(float, args.inputs))
    except ValueError:
        parser.error("expected optional max or plus-ultra followed by numeric scores")
    if len(scores) < 2:
        parser.error("provide a baseline and at least one proposal")
    budget = BUDGETS[effort]
    seed = args.seed if args.seed is not None else secrets.randbits(32)
    try:
        rows = list(replay(effort, scores, seed))
    except ValueError as error:
        parser.error(str(error))

    print(f"seed={seed} baseline=#0 budget={budget}")
    for step, temp, prob, draw, accepted, current, best in rows:
        decision = "accept" if accepted else "reject"
        print(f"#{step} T={temp:.4g} p={prob:.5g} draw={draw:.5g} {decision} "
              f"current=#{current} best=#{best}")
    position = step % PASS_LENGTH
    if step == budget:
        print(f"Budget reached. Verify #{best} against the original objective.")
    elif step == 2 * PASS_LENGTH:
        print(f"Test #{best} for a missed failure before proposing another change.")
    elif position == 0:
        print(f"Restart from #{best}. Test a different premise against the same goal.")
    elif min(step - best, position) == 2 and position < PASS_LENGTH // 2:
        print("No new best in two proposals. Try a different premise next.")


if __name__ == "__main__":
    main()
