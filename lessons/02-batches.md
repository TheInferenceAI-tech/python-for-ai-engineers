# 02 · Batching without losing the tail

[Previous](./01-validate-records.md) · [Course index](../README.md#curriculum) · [Next](./03-split-indices.md)

**Prerequisites:** Basic Python functions, lists and dictionaries.

**Outcome:** Implement `batches(items, size)` and explain its assumptions.

Batching changes how much work is handled at once. It should not silently change which records are processed. A frequent bug uses integer division to count full batches and drops the remaining items. Five records at batch size two must produce three batches, with lengths two, two and one.

This lab uses materialized Python lists. Start positions are `0, size, 2*size, ...` while the position is below the input length. A slice from `start` to `start + size` naturally handles the final short batch. Reject a zero or negative batch size before constructing the range. Reject booleans too: `True` is accepted as one by several Python APIs, but is not a useful configuration value here.

The invariants are more valuable than a handful of examples. Flattening the output must reconstruct the original sequence in order. Every batch is nonempty and no longer than the configured size. Except for the last batch, lengths equal the configured size. Empty input produces no batches.

**Exercise.** Implement `batches` and test a divisible length, a remainder, empty input, and a batch larger than the input. In the reference example `[1, 2, 3, 4, 5]` with size two, record five must still reach the consumer.

This implementation makes a list of all batches. That is suitable for the tiny fixtures in this repository; it is not bounded-memory streaming. A generator can reduce peak storage, but its consumer must still apply backpressure and handle partial failures. Batch size in records also says nothing about bytes: one document can be much larger than another.

**Extension.** Write a generator variant for an iterator and compare retained memory. Design a retry key for each batch so a downstream write can be repeated without duplicating effects. Keep that delivery contract separate from the slicing algorithm.

## Worked example

```python
from reference import batches

result = batches([1, 2, 3, 4, 5], 2)
print(result)
# Expected (numeric values may be represented as floats):
# [[1, 2], [3, 4], [5]]
```

## Build and check

Edit [`exercises/02_batches.py`](../exercises/02_batches.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 02
python3 check.py --solutions
```

The [public cases](../cases/02_batches.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://docs.python.org/3/library/itertools.html#itertools.batched)
- [Continue on InferenceAI](https://theinferenceai.tech/learn)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
