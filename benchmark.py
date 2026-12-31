"""Print the six audit tables for airdive-lab."""
from airdive_lab import (ALL, BASE, HELPED, LEAD_OWN_LIST, LEAD_PEER_LIST,
                         SELECTIVE, SWAP_SHIFT, TASKS, consistent_denominators,
                         gains, lead_arithmetic, per_task_decomposition,
                         selection_space, wilson)


def main():
    g = gains()
    print("== 1. Headline gains (points / relative) ==")
    print(f"helped {HELPED}/{TASKS} tasks = {100*HELPED/TASKS:.1f}% of tasks")
    print(f"selective {float(BASE)} -> {float(SELECTIVE)}: "
          f"+{float(g['selective_points']):.1f} pts, "
          f"+{100*float(g['selective_relative']):.1f}% relative")
    print(f"help-all  {float(BASE)} -> {float(ALL)}: "
          f"+{float(g['all_points']):.1f} pts, "
          f"+{100*float(g['all_relative']):.1f}% relative")
    print(f"selective beats help-all by "
          f"{float(g['selective_vs_all_points']):.1f} pts")

    d = per_task_decomposition()
    print("\n== 2. Per-task decomposition (equal task weighting) ==")
    print(f"7 helped tasks carry {float(d['helped_sum_points']):.1f} "
          f"point-tasks = mean +{float(d['helped_mean_points']):.1f} pts each")
    print(f"20 unhelped tasks implied mean "
          f"{float(d['unhelped_mean_points']):.2f} pts each when helped")

    la = lead_arithmetic()
    print("\n== 3. Whose list decides the comparison ==")
    print(f"lead {float(LEAD_PEER_LIST)} pts (peer list) vs "
          f"{float(LEAD_OWN_LIST)} pts (own list): shift "
          f"{float(la['margin_shift_points']):.1f} pts, ratio "
          f"{float(la['margin_ratio']):.2f}x")
    print(f"OpenVLA-OFT under pi_0.5's list = "
          f"{float(la['oft_under_pi_list']):.1f}% (pinned by 78.2 - 51.2)")
    print(f"20 new tasks, equal-length swap shift {float(SWAP_SHIFT)} pts "
          f"= {100*float(la['swap_shift_vs_margin_shift']):.0f}% of the "
          f"27.7-pt shift above")

    print("\n== 4. Selection space ==")
    print(f"C(27,7) = {selection_space():,} possible 7-task lists; ranking "
          f"by rescues-disruptions on the scored episodes would be "
          f"in-sample selection")

    cd = consistent_denominators()
    print("\n== 5. Denominators consistent with 57.8/78.2/71.4 (1 dp) ==")
    print(f"smallest any N: {cd['any_n'][0]} episodes, successes "
          f"{cd['any_n'][1]}")
    n, per, counts = cd["equal_per_task"]
    print(f"smallest equal-per-task: {per}/task, N={n}, successes {counts}")
    print("abstract prints no episode count, so the true N is unknown")

    print("\n== 6. Illustrative Wilson 95% intervals (unpaired) ==")
    for n in (270, 540, 1350, 2700):
        lo_b, hi_b = wilson(BASE, n)
        lo_s, hi_s = wilson(SELECTIVE, n)
        print(f"N={n:5d}: base [{lo_b:.1f},{hi_b:.1f}]  "
              f"selective [{lo_s:.1f},{hi_s:.1f}]")
    print("paired same-start design would narrow these; abstract gives "
          "no CI, seed count or per-task table")


if __name__ == "__main__":
    main()
