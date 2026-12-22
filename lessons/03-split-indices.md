# 03 · Reproducible splits and leakage boundaries

[Previous](./02-batches.md) · [Course index](../README.md#curriculum) · [Next](./04-standardize.md)

**Prerequisites:** Basic Python functions, lists and dictionaries.

**Outcome:** Implement `split_indices(count, test_fraction, seed=0)` and explain its assumptions.

A reproducible split is a contract over row identities. Construct indices, shuffle them with a local random generator, and separate the resulting list into disjoint training and test indices. Returning indices rather than copied records makes it easier to apply exactly the same partition to features, labels and provenance metadata.

This lab uses `ceil(count * test_fraction)` test examples, clamped to leave at least one observation in each partition. For five observations and fraction `0.4`, there are two test observations. Seed seven produces training indices `[4, 0, 3]` and test indices `[1, 2]` under the tested Python implementation. Persisting the indices is stronger provenance than persisting the seed alone when datasets or runtimes may change.

Use `random.Random(seed)` rather than resetting Python's global random state. A library helper should not change randomness used elsewhere by its caller. The split must contain every index exactly once, with no overlap, and must be deterministic for the same inputs and runtime.

**Exercise.** Implement this split, then verify the partition invariants for several counts and fractions. Reject fewer than two observations and fractions outside the open interval `(0, 1)`. Explain why reproducibility does not establish that the split matches the deployment problem.

A shuffled row split is inappropriate when the same person appears in multiple rows, when nearby timestamps reveal future information, or when data has household/device/document groups. Those cases need group or temporal boundaries. Fit scalers and other learned transforms only on the training partition after the split.

**Extension.** Create a time-ordered split and a group-disjoint split. Compare which identities appear in each side, and write down the deployment question each protocol estimates. Do not select the split after seeing which one gives the highest test score.

## Worked example

```python
from reference import split_indices

result = split_indices(5, 0.4, 7)
print(result)
# Expected (numeric values may be represented as floats):
# {'train': [4, 0, 3], 'test': [1, 2]}
```

## Build and check

Edit [`exercises/03_split_indices.py`](../exercises/03_split_indices.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 03
python3 check.py --solutions
```

The [public cases](../cases/03_split_indices.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://docs.python.org/3/library/random.html#random.Random)
- [Continue on InferenceAI](https://theinferenceai.tech/learn)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
