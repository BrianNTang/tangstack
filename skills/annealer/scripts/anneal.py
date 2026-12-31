"""Replay a measured search in meaningful score units. Higher is better."""

import argparse
import math
import random
import secrets

BUDGETS = {"normal": 10, "hard": 16, "max": 32}
ALIASES = {
    "low": "normal",
    "medium": "hard",
    "even-harder": "hard",
    "high": "max",
    "plus-ultra": "max",
    "go-max": "max",
    "full-delusion": "max",
    "max-delusion": "max",
    "adamantium": "max",
    "mithril": "max",
    "to-the-moon": "max",
    "united-states-of-smash": "max",
    "united-states-smash": "max",
}


def effort_name(value):
    name = "-".join(value.strip().lower().rstrip("!").split())
    return ALIASES.get(name, name)


def pass_position(effort, step):
    length = BUDGETS[effort] // 2 if effort == "max" else BUDGETS[effort]
    offset = length if step > length else 0
    return length, offset


def temperature(step, length, stalled, start=1.0):
    """Explore until halfway through a pass, then cool geometrically to 0.1."""
    halfway = length // 2
    if step <= halfway:
        return start * (4.0 if stalled >= 2 else 1.0)
    return start * (0.1 / start) ** ((step - halfway) / (length - halfway))


def replay(effort, scores, seed):
    effort = effort_name(effort)
    budget = BUDGETS[effort]
    start = 4.0 if effort == "max" else 1.0
    if not 1 <= len(scores) <= budget + 1:
        raise ValueError(f"provide a baseline and at most {budget} proposals")
    if not all(map(math.isfinite, scores)):
        raise ValueError("scores must be finite")

    rng = random.Random(seed)
    current = best = 0
    for step, score in enumerate(scores[1:], 1):
        # Plus Ultra starts a second pass from the best result with a fresh stall count.
        length, offset = pass_position(effort, step)
        stalled = step - 1 - max(best, offset)
        temp = temperature(step - offset, length, stalled, start)
        delta = score - scores[current]
        probability = math.exp(min(0.0, delta) / temp)
        draw = rng.random()
        accepted = draw < probability
        if accepted:
            current = step
            if score > scores[best]:
                best = step
        if step == length and step < budget:
            current = best
        yield step, temp, probability, draw, accepted, current, best


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "effort", type=effort_name, choices=BUDGETS,
        metavar="{normal,hard,plus-ultra}", help="max remains an alias for Plus Ultra",
    )
    parser.add_argument("baseline", type=float)
    parser.add_argument("proposals", type=float, nargs="+", help="in evaluation order")
    parser.add_argument("--seed", type=int, help="reuse the first seed for each new step")
    args = parser.parse_args()
    scores = [args.baseline, *args.proposals]
    budget = BUDGETS[args.effort]
    seed = args.seed if args.seed is not None else secrets.randbits(32)
    try:
        rows = list(replay(args.effort, scores, seed))
    except ValueError as error:
        parser.error(str(error))

    print(f"seed={seed} baseline=#0 budget={budget}")
    for step, temp, prob, draw, accepted, current, best in rows:
        decision = "accept" if accepted else "reject"
        print(f"#{step} T={temp:.4g} p={prob:.5g} draw={draw:.5g} {decision} "
              f"current=#{current} best=#{best}")
    length, offset = pass_position(args.effort, step)
    if step == budget:
        print(f"Budget reached. Verify #{best} against the original objective.")
    elif step == length:
        print(f"Restart from #{best}. Test a different premise against the same goal.")
    elif step - max(best, offset) == 2 and step - offset < length // 2:
        print("No new best in two proposals. Try a different premise next.")


if __name__ == "__main__":
    main()
