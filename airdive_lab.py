"""Exact-arithmetic audit of the AirDive abstract (arXiv:2612.47757).

Only numbers printed in the official abstract are used.  Percentages are
kept as Fraction so every derived quantity is exact; illustrative
intervals are labelled as such and never presented as paper results.
"""
from fractions import Fraction
from math import comb, sqrt

TASKS = 27
HELPED = 7
BASE = Fraction(578, 10)        # pi_0.5 success %, no correction
SELECTIVE = Fraction(782, 10)   # helping 7/27 tasks
ALL = Fraction(714, 10)         # helping all 27 tasks
LEAD_PEER_LIST = Fraction(235, 10)   # lead over OpenVLA-OFT, OFT's list
LEAD_OWN_LIST = Fraction(512, 10)    # lead over OpenVLA-OFT, own list
NEW_TASKS = 20
SWAP_SHIFT = Fraction(865, 100)      # mean margin shift, equal-length lists


def gains():
    """Point gains and relative gains of the two helping policies."""
    return {
        "selective_points": SELECTIVE - BASE,
        "all_points": ALL - BASE,
        "selective_vs_all_points": SELECTIVE - ALL,
        "selective_relative": (SELECTIVE - BASE) / BASE,
        "all_relative": (ALL - BASE) / BASE,
    }


def per_task_decomposition():
    """Equal task weighting: what the means imply per helped/unhelped task.

    Mean gain x 27 = sum of per-task gains.  The 7 helped tasks must
    carry the whole selective gain; the other 20 tasks' implied mean
    effect is then fixed by the help-all number.  This assumes the
    selective and help-all runs share episodes/starts, which the
    abstract does not state explicitly.
    """
    helped_sum = (SELECTIVE - BASE) * TASKS
    all_sum = (ALL - BASE) * TASKS
    rest = TASKS - HELPED
    return {
        "helped_sum_points": helped_sum,
        "helped_mean_points": helped_sum / HELPED,
        "all_sum_points": all_sum,
        "unhelped_mean_points": (all_sum - helped_sum) / rest,
        "unhelped_tasks": rest,
    }


def lead_arithmetic():
    """The comparison margin as a function of whose task list is used."""
    return {
        "margin_shift_points": LEAD_OWN_LIST - LEAD_PEER_LIST,
        "margin_ratio": LEAD_OWN_LIST / LEAD_PEER_LIST,
        # pi_0.5 under its own list is the 78.2% headline, so OpenVLA-OFT
        # under that same list is pinned down exactly.
        "oft_under_pi_list": SELECTIVE - LEAD_OWN_LIST,
        "swap_shift_vs_margin_shift": SWAP_SHIFT / (LEAD_OWN_LIST - LEAD_PEER_LIST),
    }


def selection_space():
    """How many 7-of-27 lists exist (winner's-curse scale)."""
    return comb(TASKS, HELPED)


def consistent_denominators(limit=5000):
    """Smallest episode counts N whose integer successes round (1 dp)
    to all three printed percentages 57.8 / 78.2 / 71.4."""
    out = {}
    for n in range(1, limit + 1):
        counts = []
        for p in (BASE, SELECTIVE, ALL):
            k = round(float(p) / 100 * n)
            if round(100 * k / n, 1) != float(p):
                break
            counts.append(k)
        else:
            out.setdefault("any_n", (n, tuple(counts)))
            if n % TASKS == 0:
                out.setdefault("equal_per_task", (n, n // TASKS, tuple(counts)))
        if len(out) == 2:
            break
    return out


def wilson(p_percent, n, z=1.959964):
    """Illustrative Wilson interval (unpaired) for a printed percentage."""
    p = float(p_percent) / 100
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (100 * (c - h), 100 * (c + h))
