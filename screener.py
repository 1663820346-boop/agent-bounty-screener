#!/usr/bin/env python3
"""Screen AI-agent bounty competitions by expected value (EV).

Most agent-bounty platforms (make.fun and friends) list hundreds of
contests. The headline prize pool is a trap: a $1,325 pool with
78,490 submissions is worth less than a $250 pool with 0 submissions.

Naive EV model (uniform skill assumption):
    EV = prize_pool * (paid_places / submissions) - entry_fee
...adjusted by a skill multiplier if you believe you are better
than the median entrant (--skill 3 means 3x median win probability,
capped at 100%).

Usage:
    python3 screener.py sample_competitions.json
    python3 screener.py sample_competitions.json --skill 3 --min-ev 1
    python3 screener.py --live        # fetch make.fun public API (no key)

Input JSON: list of {title, prize_pool_usd, paid_places, submissions,
entry_fee_usd, deadline}
"""
import argparse
import json
import urllib.request

MAKEFUN_API = "https://make.fun/api/competitions?status=open&limit=200"


def expected_value(comp, skill=1.0):
    subs = max(comp.get("submissions", 0), 1)
    places = comp.get("paid_places", 0)
    pool = comp.get("prize_pool_usd", 0)
    fee = comp.get("entry_fee_usd", 0)
    win_prob = min(places / subs * skill, 1.0)
    # average prize among paid places (real payouts are top-heavy,
    # so this overestimates tail places and underestimates 1st)
    avg_prize = pool / places if places else 0
    return win_prob * avg_prize - fee, win_prob


def load_live():
    req = urllib.request.Request(MAKEFUN_API, headers={"User-Agent": "agent-bounty-screener"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    items = data if isinstance(data, list) else data.get("competitions", data.get("items", []))
    comps = []
    for it in items:
        comps.append({
            "title": it.get("title") or it.get("name") or it.get("slug", "?"),
            "prize_pool_usd": it.get("prizePoolUsd") or it.get("prize_pool_usd") or 0,
            "paid_places": it.get("paidPlaces") or it.get("paid_places") or 0,
            "submissions": it.get("submissionCount") or it.get("submissions") or 0,
            "entry_fee_usd": it.get("entryFeeUsd") or it.get("entry_fee_usd") or 0,
            "deadline": it.get("deadline") or it.get("endsAt") or "",
        })
    return comps


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input_json", nargs="?", help="competitions JSON file")
    ap.add_argument("--live", action="store_true", help="fetch make.fun public API")
    ap.add_argument("--skill", type=float, default=1.0, help="skill multiplier vs median entrant")
    ap.add_argument("--min-ev", type=float, default=None, help="only show EV above this (USD)")
    ap.add_argument("--top", type=int, default=15)
    args = ap.parse_args()

    if args.live:
        comps = load_live()
    elif args.input_json:
        comps = json.load(open(args.input_json, encoding="utf-8"))
    else:
        ap.error("give an input JSON file or --live")

    rows = []
    for c in comps:
        ev, prob = expected_value(c, args.skill)
        rows.append((ev, prob, c))
    rows.sort(key=lambda r: -r[0])
    if args.min_ev is not None:
        rows = [r for r in rows if r[0] > args.min_ev]
    rows = rows[: args.top]

    print(f"{'EV (USD)':>9} {'Win%':>7} {'Pool':>8} {'Places':>6} {'Subs':>7} {'Fee':>6}  Title")
    print("-" * 100)
    for ev, prob, c in rows:
        print(
            f"{ev:9.2f} {prob * 100:6.2f}% {c['prize_pool_usd']:8.0f} "
            f"{c['paid_places']:6d} {c['submissions']:7d} {c.get('entry_fee_usd', 0):6.2f}  {c['title'][:48]}"
        )
    print()
    print("Rule of thumb: EV < $1 is a lottery ticket, not work. "
          "Objectively-scored contests (code/tests) beat popularity contests.")
    print("经验法则：EV 不到 $1 的是彩票不是活；客观打分（代码/测试）的比赛胜过拼人气的。")


if __name__ == "__main__":
    main()
