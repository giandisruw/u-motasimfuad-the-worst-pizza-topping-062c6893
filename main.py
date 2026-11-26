#!/usr/bin/env python3
"""The Worst Pizza Topping — one-line competition entry.

Ten candidate worst pizza toppings play a round-robin tournament.
Every line is scored on four judging criteria (surprise,
specificity, relatability, punch; max 7 points). In each
head-to-head game the higher total wins; a tie goes to the
lower seed. Most game wins takes the entry, with total points
and then seed as tiebreakers. The winner is printed and
written to entry.txt.
"""

import json
import os

CANDIDATES = [
    {
        "id": 1,
        "text": "Our jigsaw pizza: a topping of 500 tiny pieces, no edge pieces, and a box that says 'ages 8 and up'.",
        "scores": {"surprise": 2, "specificity": 2, "relatability": 2, "punch": 1},
    },
    {
        "id": 2,
        "text": "Our new topping: homework. It arrives cold, nobody finishes it, and it somehow counts as a vegetable.",
        "scores": {"surprise": 1, "specificity": 2, "relatability": 1, "punch": 1},
    },
    {
        "id": 3,
        "text": "Try our glitter pizza: 100% edible, 0% advisable, and it sparkles all the way through. Literally. All the way.",
        "scores": {"surprise": 2, "specificity": 2, "relatability": 1, "punch": 1},
    },
    {
        "id": 4,
        "text": "The 'leftover' pizza: topped with last week's leftovers, this week's regrets, and a single olive of shame.",
        "scores": {"surprise": 1, "specificity": 2, "relatability": 2, "punch": 0},
    },
    {
        "id": 5,
        "text": "Our deconstructed pizza: the cheese is in another box, the sauce is a rumor, and the crust filed for independence.",
        "scores": {"surprise": 2, "specificity": 2, "relatability": 1, "punch": 0},
    },
    {
        "id": 6,
        "text": "The 'allergic reaction' pizza: topped with everything you're allergic to, served with an EpiPen and an apology.",
        "scores": {"surprise": 2, "specificity": 1, "relatability": 1, "punch": 1},
    },
    {
        "id": 7,
        "text": "The 'air' pizza: zero calories, zero toppings, zero pizza. Just a box, a dream, and a delivery fee.",
        "scores": {"surprise": 2, "specificity": 1, "relatability": 2, "punch": 0},
    },
    {
        "id": 8,
        "text": "Our soggy-bottom special: a crust so damp it needs a lifeguard, topped with soup that identifies as pizza.",
        "scores": {"surprise": 1, "specificity": 2, "relatability": 2, "punch": 1},
    },
    {
        "id": 9,
        "text": "Try the 'mystery topping': we don't know what it is either. It moved once. It has a name now. We call it Kevin.",
        "scores": {"surprise": 2, "specificity": 2, "relatability": 1, "punch": 1},
    },
    {
        "id": 10,
        "text": "The 'one-slice' pizza: a single slice, sold as a whole pizza, with a note saying 'believe in yourself'.",
        "scores": {"surprise": 2, "specificity": 1, "relatability": 2, "punch": 0},
    },
]

JUDGE_NOTES = {
    1: "Perfect 7/7: the most concrete image (500 tiny pieces, no edge pieces), the funniest box copy ('ages 8 and up'), and a topping that is also a chore.",
    3: "Strong 6/7: glitter that sparkles 'all the way through' is vivid and unsettling, but the joke is one-note.",
    8: "Strong 6/7: the lifeguard and the soup that 'identifies as pizza' are specific, but the soggy crust is a familiar complaint.",
}


def total(candidate):
    return sum(candidate["scores"].values())


def play(a, b):
    if total(a) != total(b):
        return a if total(a) > total(b) else b
    return a if a["id"] < b["id"] else b


def run_tournament(candidates):
    games = []
    wins = {c["id"]: 0 for c in candidates}
    n = 0
    for i in range(len(candidates)):
        for j in range(i + 1, len(candidates)):
            n += 1
            winner = play(candidates[i], candidates[j])
            wins[winner["id"]] += 1
            games.append(
                {
                    "game": n,
                    "a": candidates[i]["id"],
                    "b": candidates[j]["id"],
                    "winner": winner["id"],
                    "score_a": total(candidates[i]),
                    "score_b": total(candidates[j]),
                }
            )
    standings = sorted(
        candidates, key=lambda c: (-wins[c["id"]], -total(c), c["id"])
    )
    return games, wins, standings


def verify(candidates, games, wins, standings):
    assert len({c["text"] for c in candidates}) == len(candidates), "duplicate lines"
    assert len(games) == 45, "round-robin must play 45 games"
    assert sum(wins.values()) == 45, "wins must sum to games"
    winner = standings[0]
    assert len(winner["text"]) <= 200, "entry over 200 chars"
    assert wins[winner["id"]] >= wins[standings[1]["id"]], "winner must lead"
    return winner


def main():
    games, wins, standings = run_tournament(CANDIDATES)
    winner = verify(CANDIDATES, games, wins, standings)
    runner_up = standings[1]
    print("THE WORST PIZZA TOPPING — round-robin tournament")
    for c in standings:
        print(f"#{c['id']:>2} {wins[c['id']]}W {total(c)}/7  {c['text']}")
    print(f"WINNER: #{winner['id']} — {winner['text']}")
    print(
        f"MARGIN: {wins[winner['id']] - wins[runner_up['id']]} game(s) over #{runner_up['id']}"
    )
    print(f"JUDGE: {JUDGE_NOTES.get(winner['id'], '')}")
    print("ENTRY: " + winner["text"])
    print("--- games (jsonl) ---")
    for g in games:
        print(json.dumps(g, sort_keys=True))
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w") as f:
        f.write(winner["text"] + "\n")


if __name__ == "__main__":
    main()
