[![InferenceAI — Python for AI Engineers](assets/banner.svg)](https://theinferenceai.tech)

# Python for AI Engineers

[![Checks](https://github.com/TheInferenceAI-tech/python-for-ai-engineers/actions/workflows/check.yml/badge.svg)](https://github.com/TheInferenceAI-tech/python-for-ai-engineers/actions/workflows/check.yml) · **Python 3.11+** · **Standard library only** · [MIT](LICENSE)

Five practical Python labs: data contracts, batching, reproducible splits, leakage-free scaling and safe joins. Standard library only.

**[Start learning](#quick-start)** · **[Curriculum](#curriculum)** · **[How to practice](#how-to-practice)** · **[Contribute](CONTRIBUTING.md)**

## Who this is for

Basic Python functions, lists and dictionaries. This repository contains written lecture notes and small runnable experiments. It is an initial focused course, with 5 shipped exercises; it does not claim a complete degree, production service, recorded-video series or hiring outcome.

## Quick start

```bash
git clone https://github.com/TheInferenceAI-tech/python-for-ai-engineers.git
cd python-for-ai-engineers
python3 check.py --list
python3 check.py --solutions
python3 -m examples.demo
```

No dependency installation or account is required. `--solutions` should print 5 `PASS` lines. The demo prints results from the first worked example in each lesson. These checks use tiny synthetic fixtures, not a model download, database, network call or GPU.

## Curriculum

![Learning path: contracts, then batches, then reproducibility](assets/learning-path.svg)


Each unit follows **understand → implement → test → explain**. Read in order or choose a unit whose prerequisites you can already demonstrate.

| Unit | Lecture and worked example | Exercise | Test contract |
|---|---|---|---|
| 01 | [Data contracts before data science](lessons/01-validate-records.md) | [Implement](exercises/01_validate_records.py) | [Cases](cases/01_validate_records.json) |
| 02 | [Batching without losing the tail](lessons/02-batches.md) | [Implement](exercises/02_batches.py) | [Cases](cases/02_batches.json) |
| 03 | [Reproducible splits and leakage boundaries](lessons/03-split-indices.md) | [Implement](exercises/03_split_indices.py) | [Cases](cases/03_split_indices.json) |
| 04 | [Fit preprocessing on training data only](lessons/04-standardize.md) | [Implement](exercises/04_standardize.py) | [Cases](cases/04_standardize.json) |
| 05 | [Joins that preserve business totals](lessons/05-join-events.md) | [Implement](exercises/05_join_events.py) | [Cases](cases/05_join_events.json) |

## Explore these ideas on InferenceAI

These related pages extend the local material; the website exercises can have different inputs and test contracts.

- [Programming foundations track](https://theinferenceai.tech/learn/programming-foundations)
- [Coding problems](https://theinferenceai.tech/problems)

## How to practice

1. Read the lecture and calculate its worked example before opening the reference.
2. Edit the corresponding file under `exercises/`. Fresh starters intentionally contain a TODO exception.
3. Run `python3 check.py --exercise 01` (replace `01` with the unit ID). A failing starter is expected; explain each failed case and implement the contract.
4. Add a counterexample or invariant, compare your approach with `reference.py`, and write down a limitation.

Use `python3 check.py --exercise 01 --file path/to/your_solution.py` for another local file. The checker imports and executes that file as normal Python; it is not a security sandbox. Public exercise tests are not hidden assessments or proof of general correctness.

## Verify the repository

```bash
python3 tools/check_repository.py
python3 -m unittest discover -s tests -v
python3 check.py --solutions
```

CI runs these contracts, mathematical/property checks, syntax checks and demos on Python 3.11 and 3.13. It uses hosted runners with read-only tokens. No credentials or paid provider are needed. See [maintenance and release policy](MAINTAINERS.md) and [changes](CHANGELOG.md).

## From a lab to a real system

These functions make assumptions visible. Before reuse, define numeric/input bounds, failure behavior, data and model versions, authorization, load, observability and deployment acceptance for your actual application. A passing small fixture is not a benchmark, independent technical review or production-readiness certificate.

## Continue learning

- [Choose your next track](https://github.com/TheInferenceAI-tech/ai-engineering-roadmap)
- [Learn on InferenceAI](https://theinferenceai.tech/learn)
- [Explore all public learning repositories](https://github.com/TheInferenceAI-tech)

Original notes, reference code and synthetic fixtures are released under [MIT](LICENSE). Feedback and corrections are welcome through issues and pull requests. Current maintainer: [@harshalDharpure](https://github.com/harshalDharpure). Read [contributing](CONTRIBUTING.md), [community conduct](CODE_OF_CONDUCT.md) and [security reporting](SECURITY.md).
