# Database-index decision card

[Visual brief](brief.md) · [Full guide](index.html) · [Evidence](sources.md)

Use this 20-minute worksheet before adding an index. If you don't have a test database, start with the in-memory example in section 3. For a real decision, use a representative query and data shape; do not change a production database just to complete this exercise.

## 1. Name the reader-visible problem

- Query or operation: ____________________________________________
- Slow or expensive symptom: ____________________________________
- Representative environment and data size: _____________________
- Success threshold: ____________________________________________

## 2. Describe the access pattern

| Question | Observation |
| --- | --- |
| Which columns filter or join rows? |  |
| Which columns order the result? |  |
| Which columns are returned? |  |
| Roughly what fraction of rows match? |  |
| How often does this table change? |  |

## 3. Predict, then inspect

- Predicted plan without the candidate index: ____________________
- Candidate key order and reason: ________________________________
- Existing index that may already cover this prefix: _____________
- Actual before-plan evidence: ___________________________________
- Actual after-plan evidence in a safe test environment: __________

### Try the plan on invented orders

This example uses Python 3 with its `sqlite3` module, 1,001 fictional orders, and a database that exists only in memory. No account, server, or real data is needed. If the module isn't available, leave the actual-plan fields blank and record that gap.

Predict which plan will scan the table and which will use the index. Copy the code to a new local file named `index_plan_demo.py` and run `python3 index_plan_demo.py`.

```python
import sqlite3
from contextlib import closing

query = "SELECT id, status FROM orders WHERE customer_email = ?"
email = ("reader@example.test",)

with closing(sqlite3.connect(":memory:", cached_statements=0)) as db:
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_email TEXT, status TEXT)")
    db.executemany(
        "INSERT INTO orders (customer_email, status) VALUES (?, ?)",
        ((f"buyer{i}@example.test", "open") for i in range(1000)),
    )
    db.execute("INSERT INTO orders (customer_email, status) VALUES (?, 'shipped')", email)

    before = db.execute("EXPLAIN QUERY PLAN " + query, email).fetchone()[3]
    rows_before = db.execute(query, email).fetchall()
    db.execute("CREATE INDEX orders_customer_email_idx ON orders (customer_email)")
    after = db.execute("EXPLAIN QUERY PLAN " + query, email).fetchone()[3]
    rows_after = db.execute(query, email).fetchall()

    print("Before:", before)
    print("After:", after)
    print("Same result:", rows_before == rows_after, rows_after)
```

Copy the two plan lines into the before/after fields above. In this example, look for `SCAN orders`, then a `SEARCH` using `orders_customer_email_idx`. Both queries should return only order 1001, with status `shipped`. [SQLite's plan guide](https://www.sqlite.org/eqp.html) explains the labels; the exact wording can vary by version.

**Limit:** The output shows how SQLite found the row, not how fast either query was. This toy run does not fill in section 4 or justify building an index on a live database.

## 4. Count both sides

| Evidence | Before | After |
| --- | --- | --- |
| Representative read work or latency |  |  |
| Representative insert/update work or latency |  |  |
| Index storage |  |  |
| Build/lock impact |  |  |

**Decision:** keep, revise or remove the candidate index because ________________.

**Stop:** If you cannot obtain a representative plan or safely reproduce the workload, record the evidence gap instead of declaring the index successful.
