# 05 · Joins that preserve business totals

[Previous](./04-standardize.md) · [Course index](../README.md#curriculum)

**Prerequisites:** Basic Python functions, lists and dictionaries.

**Outcome:** Implement `join_events(users, events)` and explain its assumptions.

A join can create a convincing report with an inflated total. If the user dimension has two rows for the same ID, one event can match both rows. A two-euro purchase suddenly appears twice without any exception from the database or dataframe library. Declare the expected join cardinality before using the result.

Here the relationship is many events to one user. Build a lookup whose user keys must be unique. For each event, require a known user ID and a finite amount, then attach the user's name. Retain one output record per input event and preserve event order. Unknown users are an error in this exercise; a different application might explicitly retain them in a separate reconciliation queue.

For one user and two events of amounts two and three, the output still has two rows and total five. Duplicate user IDs must fail before any event is processed. Checking output row count alone is insufficient in general: filtering unknown users can reduce counts while a duplicate key elsewhere increases them by the same amount.

**Exercise.** Implement the lookup and join without mutating either input. Check unique keys, unknown references, empty inputs and repeated events. A repeated event is retained here because no event identity exists in the contract. Do not invent deduplication semantics by comparing whole rows.

Amounts use floats only to keep the example small. Real money usually needs integer minor units or explicit decimal rounding rules. Matching an event to a user does not itself establish consent to expose the user's identity in a report.

**Extension.** Add a unique event ID and a replay policy. Reconcile counts and totals before and after the join, and document why a repeated event should be rejected, ignored or versioned. Then test a late-arriving user dimension update.

## Worked example

```python
from reference import join_events

result = join_events([{'id': 'u', 'name': 'Ada'}], [{'user_id': 'u', 'amount': 2}, {'user_id': 'u', 'amount': 3}])
print(result)
# Expected (numeric values may be represented as floats):
# [{'user_id': 'u', 'name': 'Ada', 'amount': 2.0}, {'user_id': 'u', 'name': 'Ada', 'amount': 3.0}]
```

## Build and check

Edit [`exercises/05_join_events.py`](../exercises/05_join_events.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 05
python3 check.py --solutions
```

The [public cases](../cases/05_join_events.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://pandas.pydata.org/docs/user_guide/merging.html#merge-key-uniqueness)
- [Continue on InferenceAI](https://theinferenceai.tech/learn)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
