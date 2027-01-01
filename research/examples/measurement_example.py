"""FID-126. What does a second question add?

Enumerate fictional answers and choices under known probabilities. No fitting,
participant data or network access. Run with Python 3.10 or later.
"""
from fractions import Fraction as F
from itertools import product
from math import log

FIRST = F(3, 4)


def choices(high, diversion):
    """Probabilities of delegation, reserved review and takeover, in order."""
    delegate = F(1, 5) if high else F(4, 5)
    review = F(7, 20) if high else F(3, 20)
    takeover = 1 - delegate - review
    review += delegate * diversion
    delegate *= 1 - diversion
    return delegate, review, takeover


def joint(accuracy, copy_probability=F(0), *, diversion=F(0), measure_caution=False):
    """Return joint masses by visible answers, integrating out hidden states.

    Perceived risk is equally likely to be low or high. The first answer
    reports it correctly 75% of the time. The second answer copies the first
    with the stated probability, otherwise it reads risk independently or,
    in a sensitivity check, reads a separate, equally likely caution flag.
    """
    if not (0 <= accuracy <= 1 and 0 <= copy_probability <= 1):
        raise ValueError("Probabilities must lie between zero and one.")
    if not 0 <= diversion <= 1:
        raise ValueError("The share redirected to review must be between zero and one.")
    mass = {(a, b): [F(0)] * 3 for a, b in product(range(2), repeat=2)}
    for high, flag, first, second in product(range(2), repeat=4):
        p_first = FIRST if first == high else 1 - FIRST
        target = flag if measure_caution else high
        independent = accuracy if second == target else 1 - accuracy
        p_second = (copy_probability * int(first == second)
                    + (1 - copy_probability) * independent)
        p = F(1, 4) * p_first * p_second
        for i, chance in enumerate(choices(high, diversion * flag)):
            mass[first, second][i] += p * chance
    return mass


def brier(accuracy, copy_probability=F(0)):
    """Binary squared error for delegation versus either form of oversight."""
    total = F(0)
    for yes, review, takeover in joint(accuracy, copy_probability).values():
        no = review + takeover
        if no + yes:
            total += no * yes / (no + yes)
    return total


def log_loss(accuracy, copy_probability=F(0), **mechanism):
    """Expected three-choice log loss in nats, conditional on visible answers."""
    mass = joint(accuracy, copy_probability, **mechanism)
    return -sum(float(p) * log(p / sum(row))
                for row in mass.values() for p in row if p)


if __name__ == "__main__":
    print("FID-126 | Lower is better in both columns")
    print(f"{'Risk alone drives choices':38} {'Binary Brier':>13} {'3-way loss':>12}")
    for label, accuracy, copying in [
        ("Copy the first estimate", FIRST, F(1)),
        ("Copy half the time", FIRST, F(1, 2)),
        ("Independent second estimate", FIRST, F(0)),
        ("More accurate willingness proxy", F(9, 10), F(0)),
        ("Matched willingness proxy", FIRST, F(0)),
    ]:
        print(f"{label:38} {float(brier(accuracy, copying)):13.6f}"
              f" {log_loss(accuracy, copying):12.6f}")
    print("\nShare redirected by caution | 3-way loss at 75% accuracy")
    print("Redirected   Second risk   Caution rating")
    for share in (F(1, 2), F(1)):
        risk = log_loss(FIRST, diversion=share)
        rating = log_loss(FIRST, diversion=share, measure_caution=True)
        print(f"{float(share):10.0%} {risk:13.6f} {rating:16.6f}")
