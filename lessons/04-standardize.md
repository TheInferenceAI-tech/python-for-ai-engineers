# 04 · Fit preprocessing on training data only

[Previous](./03-split-indices.md) · [Course index](../README.md#curriculum) · [Next](./05-join-events.md)

**Prerequisites:** Basic Python functions, lists and dictionaries.

**Outcome:** Implement `standardize(train_values, values)` and explain its assumptions.

Standardization is a learned transform, even though it has no neural network. Estimate a mean and scale from training observations, then reuse those exact parameters for validation, test and serving data. Let the training values be `x_1 ... x_n`. This lab uses population variance: `mean = sum(x)/n`, `variance = sum((x-mean)^2)/n`, and `z = (x-mean)/scale`.

For training values `[1, 3]`, the mean is two and the population standard deviation is one. Applying the transform to `[1, 3, 101]` gives `[-1, 1, 99]`. The large held-out value must not pull the fitted mean toward itself. If it does, the preprocessing has already used information from the evaluation data.

For a constant training feature, the scale is set to one. Training values then transform to zero, while a different serving value remains visible as a deviation from the training mean. This convention avoids division by zero; it does not prove that the feature is useful or that production drift is harmless.

**Exercise.** Return the fitted mean, fitted scale, and transformed application values. Reject an empty training sequence and nonfinite numbers. Do not refit when applying to new data. Test that changing only held-out values leaves the fitted parameters unchanged.

This is a one-dimensional teaching implementation using ordinary floating-point arithmetic. Extremely large magnitudes can overflow squared deviations. Production transformations need an explicit numeric range, dtype, feature ordering, missing-value policy and versioned artifact. Streaming variance requires another algorithm and additional tests.

**Extension.** Add a fit/transform object for multiple columns. Serialize its parameters and feature names. Demonstrate that reordering columns without updating the feature contract produces a detectable error rather than a plausible but incorrect prediction.

## Worked example

```python
from reference import standardize

result = standardize([1, 3], [1, 3, 101])
print(result)
# Expected (numeric values may be represented as floats):
# {'mean': 2.0, 'scale': 1.0, 'values': [-1.0, 1.0, 99.0]}
```

## Build and check

Edit [`exercises/04_standardize.py`](../exercises/04_standardize.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 04
python3 check.py --solutions
```

The [public cases](../cases/04_standardize.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage)
- [Continue on InferenceAI](https://theinferenceai.tech/learn)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
