# 01 · Data contracts before data science

[Course index](../README.md#curriculum) · [Next](./02-batches.md)

**Prerequisites:** Basic Python functions, lists and dictionaries.

**Outcome:** Implement `validate_records(records)` and explain its assumptions.

A pipeline can execute without producing a trustworthy dataset. Duplicate identities can make a repeated observation look like a second person; a string score can silently change ordering; a boolean is an integer subclass in Python. Start by stating the record contract before writing aggregation code.

Our input is a list of dictionaries. Each record has a nonempty string `id`, an integer label in `{0, 1}`, and a finite score in `[0, 1]`. Whitespace is trimmed from identifiers before checking uniqueness. The returned records contain only these three fields. Extra input fields are deliberately discarded, so this is a projection as well as a validator.

The order of operations matters. If `" a "` and `"a"` are checked for duplicates before normalization, both may enter the dataset and collide later. Normalize first, check uniqueness second, and only then append to the output. Build fresh dictionaries so the caller's original data remains available for diagnosis.

Consider one row with a score of `0.8` and label `1`. The score is a prediction, while the label is observed ground truth; their similar numeric representation does not make them interchangeable. Passing this structural validator establishes neither that the label is correct nor that the model is calibrated.

**Exercise.** Implement the contract without modifying the input. Reject duplicate normalized IDs, boolean labels, missing scores and scores outside the interval. Explain why silently dropping malformed rows can bias an evaluation. For a real ingestion job, decide separately whether to stop the batch or quarantine invalid rows with an auditable reason.

**Extension.** Add a schema version and a rejected-record report. Keep source row numbers, and test that logs do not include unnecessary personal data. Validation belongs at the boundary, before training and evaluation share a corrupted assumption.

## Worked example

```python
from reference import validate_records

result = validate_records([{'id': ' a ', 'label': 1, 'score': 0.8}])
print(result)
# Expected (numeric values may be represented as floats):
# [{'id': 'a', 'label': 1, 'score': 0.8}]
```

## Build and check

Edit [`exercises/01_validate_records.py`](../exercises/01_validate_records.py). The starter intentionally raises `NotImplementedError`; a fresh starter is supposed to fail until you implement it.

```bash
python3 check.py --exercise 01
python3 check.py --solutions
```

The [public cases](../cases/01_validate_records.json) make the contract inspectable. Passing them establishes only the tested behavior. Add your own edge cases and explain one limitation before considering the exercise complete. The [reference implementation](../reference.py) is available when you are ready to compare approaches.

## Source and further study

- [Primary documentation or supporting reference](https://docs.python.org/3/library/stdtypes.html#boolean-type-bool)
- [Continue on InferenceAI](https://theinferenceai.tech/learn)

The explanation and code here are original InferenceAI teaching material. Source links provide further reading; they are not affiliations, copied lectures, or evidence of independent approval.
