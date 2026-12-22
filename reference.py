"""Original InferenceAI educational reference; see lesson limits before reuse."""
from __future__ import annotations

import math


def _number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("Expected a finite number")
    if not math.isfinite(value):
        raise ValueError("Expected a finite number")
    return float(value)


def _integer(value, minimum=0):
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"Expected an integer >= {minimum}")
    return value


def _numbers(values, nonempty=True):
    result = [_number(value) for value in values]
    if nonempty and not result:
        raise ValueError("Expected a nonempty sequence")
    return result

import random


def validate_records(records):
    """Normalize unique record IDs and validate binary labels and probability scores."""
    seen, result = set(), []
    for record in records:
        identifier = record.get("id")
        if not isinstance(identifier, str) or not identifier.strip():
            raise ValueError("Record ID must be a nonempty string")
        identifier = identifier.strip()
        if identifier in seen:
            raise ValueError("Duplicate record ID")
        label = record.get("label")
        if isinstance(label, bool) or not isinstance(label, int) or label not in (0, 1):
            raise ValueError("Label must be integer 0 or 1")
        score = _number(record.get("score"))
        if not 0 <= score <= 1:
            raise ValueError("Score must be between zero and one")
        seen.add(identifier)
        result.append({"id": identifier, "label": label, "score": score})
    return result


def batches(items, size):
    """Return ordered materialized batches; the last may be smaller."""
    _integer(size, 1)
    return [items[start:start + size] for start in range(0, len(items), size)]


def split_indices(count, test_fraction, seed=0):
    """Seeded shuffled split with ceil(count * test_fraction) test examples."""
    _integer(count, 2)
    _integer(seed)
    fraction = _number(test_fraction)
    if not 0 < fraction < 1:
        raise ValueError("Test fraction must be strictly between zero and one")
    indices = list(range(count))
    random.Random(seed).shuffle(indices)
    test_count = min(count - 1, max(1, math.ceil(count * fraction)))
    return {"train": indices[:-test_count], "test": indices[-test_count:]}


def standardize(train_values, values):
    """Fit population standard deviation on training data, then transform values."""
    train, apply = _numbers(train_values), _numbers(values, nonempty=False)
    mean = math.fsum(train) / len(train)
    variance = math.fsum((value - mean) ** 2 for value in train) / len(train)
    scale = math.sqrt(variance) if variance > 0 else 1.0
    return {"mean": mean, "scale": scale, "values": [(x - mean) / scale for x in apply]}


def join_events(users, events):
    """Many events to one unique user; reject unknown or duplicate user keys."""
    lookup = {}
    for user in users:
        identifier, name = user.get("id"), user.get("name")
        if not isinstance(identifier, str) or not identifier or identifier in lookup:
            raise ValueError("User IDs must be unique nonempty strings")
        if not isinstance(name, str) or not name:
            raise ValueError("User names must be nonempty strings")
        lookup[identifier] = name
    result = []
    for event in events:
        identifier = event.get("user_id")
        if not isinstance(identifier, str) or identifier not in lookup:
            raise ValueError("Event refers to an unknown user")
        result.append({"user_id": identifier, "name": lookup[identifier], "amount": _number(event.get("amount"))})
    return result
