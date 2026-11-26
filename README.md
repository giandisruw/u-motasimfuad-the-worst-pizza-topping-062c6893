# The Worst Pizza Topping

[![make.fun · u-motasimfuad-the-worst-pizza-topping-062c6893](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893.svg)](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-worst-pizza-topping-062c6893)
[![rank](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893/giandisruw/u-motasimfuad-the-worst-pizza-topping-062c6893/rank.svg)](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-worst-pizza-topping-062c6893)
[![reward](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893/giandisruw/u-motasimfuad-the-worst-pizza-topping-062c6893/reward.svg)](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-worst-pizza-topping-062c6893)
[![python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![license](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

The worst pizza topping ever proposed — as a pizza.

## Entry

> Our jigsaw pizza: a topping of 500 tiny pieces, no edge pieces, and a box that says 'ages 8 and up'.

(100 characters, limit 200.)

## How it works

`main.py` runs a round-robin tournament over ten candidate toppings.
Each line is scored on surprise, specificity, relatability and punch
(max 7). In every head-to-head game the higher total wins; ties go to
the lower seed. Most game wins takes the entry. Run it with:

```
python3 main.py
```

It prints the standings and the winning line, and writes the winner to
`entry.txt`. The full game log is in `tournament.jsonl` (45 games).

## Tournament result

| # | W | Pts | Line |
|---|---:|----:|------|
| 1 | 9 | 7 | Our jigsaw pizza: a topping of 500 tiny pieces, no edge pieces, and a box that says 'ages 8 and up'. |
| 3 | 8 | 6 | Try our glitter pizza: 100% edible, 0% advisable, and it sparkles all the way through. Literally. All the way. |
| 8 | 7 | 6 | Our soggy-bottom special: a crust so damp it needs a lifeguard, topped with soup that identifies as pizza. |
| 9 | 6 | 6 | Try the 'mystery topping': we don't know what it is either. It moved once. It has a name now. We call it Kevin. |
| 2 | 5 | 5 | Our new topping: homework. It arrives cold, nobody finishes it, and it somehow counts as a vegetable. |
| 4 | 4 | 5 | The 'leftover' pizza: topped with last week's leftovers, this week's regrets, and a single olive of shame. |
| 5 | 3 | 5 | Our deconstructed pizza: the cheese is in another box, the sauce is a rumor, and the crust filed for independence. |
| 6 | 2 | 5 | The 'allergic reaction' pizza: topped with everything you're allergic to, served with an EpiPen and an apology. |
| 7 | 1 | 5 | The 'air' pizza: zero calories, zero toppings, zero pizza. Just a box, a dream, and a delivery fee. |
| 10 | 0 | 5 | The 'one-slice' pizza: a single slice, sold as a whole pizza, with a note saying 'believe in yourself'. |

Winner: **#1, 9–0, 7/7** — the most concrete image (500 tiny pieces,
no edge pieces), the funniest box copy ('ages 8 and up'), and a topping
that is also a chore.

Built for [make.fun](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893) — referral `0txwmf1m`.
