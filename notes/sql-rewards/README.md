# When the wrong SQL gets the right answer

How much can one misleading reward affect a preference dataset? I tested this on a single question with a small enough input space to check every case.

> How many distinct buyers placed at least one order of $50 or more?

These two queries return the same answer on the first database.

```sql
SELECT COUNT(DISTINCT buyer) FROM orders WHERE amount >= 50;
SELECT COUNT(*)              FROM orders WHERE amount >= 50;
```

| Database | Orders as (buyer, dollars) | Distinct buyers | Qualifying orders |
| --- | --- | ---: | ---: |
| A | (A, 49), (B, 50), (A, 51) | 2 | 2 |
| B | (B, 49), (A, 50), (A, 51) | 1 | 2 |

Swap the buyers on the first two orders. The dollar amounts stay fixed, but now one buyer accounts for both qualifying orders. The second query still returns 2.

## From rewards to preferences

For each scoring rule, I paired every passing query with every failing query for the same prompt. I count a pair as valid when the preferred query passes all 729 databases and the rejected query fails on at least one.

| Reward rule | Queries accepted | Wrong queries accepted | Pairs | Invalid pairs |
| --- | ---: | ---: | ---: | ---: |
| SQL executes | 13 | 11 | 0 | 0 |
| Matches the reference SQL text | 1 | 0 | 12 | 1 |
| Returns the right answer on A | 6 | 4 | 42 | 28 |
| Returns the right answer on A and B | 2 | 0 | 22 | 0 |

**Four false positives became 28 bad preferences.** Each wrong query that passed on A was preferred to seven other wrong queries. Exact text matching made the opposite mistake. It penalized a correct solution that used a `SELECT DISTINCT` subquery.

## What the experiment covers

The [script](check.py) combines two counting methods with six filter choices (five comparisons and no filter), then adds the equivalent subquery. For each combination of two buyers and three order amounts (49, 50, and 51 dollars), an order can appear zero, one, or two times. That gives 3⁶ = 729 databases. An independent Python set comprehension computes the answer for each one.

Every single database admits at least one wrong query. Together, A and B separate all 13 candidates correctly. The result measures label quality for this hand-built query set and bounded input space. No model was trained.

## Reproduce

Run these commands in this directory with Python 3.8+ and SQLite from the standard library.

```sh
python3 check.py
python3 check.py --jsonl > pairs.jsonl
```

The second command exports the 22 pairs from A and B with `prompt`, `chosen`, and `rejected` fields. All pairs share one prompt, so they should stay together when splitting a larger dataset.

The idea of checking a query across multiple databases comes from [Zhong, Yu, and Klein’s work on test suite accuracy](https://aclanthology.org/2020.emnlp-main.29/). Here the focus is how those checks affect the labels used for [preference optimization](https://papers.nips.cc/paper_files/paper/2023/hash/a85b405ed65c6477a4fe8302b5e06ce7-Abstract-Conference.html).
