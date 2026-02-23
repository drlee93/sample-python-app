"""Statistics utility module."""

import math


def mean(data):
    total = 0
    for x in data:
        total = total + x
    return total / len(data)


def variance(data):
    m = mean(data)
    total = 0
    for x in data:
        diff = x - m
        total = total + diff * diff
    return total / len(data)


def std_dev(data):
    return math.sqrt(variance(data))


def median(data):
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2
    return sorted_data[mid]


def mode(data):
    counts = {}
    for x in data:
        if x in counts:
            counts[x] = counts[x] + 1
        else:
            counts[x] = 1
    max_count = 0
    for k in counts:
        if counts[k] > max_count:
            max_count = counts[k]
    modes = []
    for k in counts:
        if counts[k] == max_count:
            modes.append(k)
    return modes


def normalize(data):
    min_val = min(data)
    max_val = max(data)
    result = []
    for x in data:
        result.append((x - min_val) / (max_val - min_val))
    return result


def percentile(data, p):
    sorted_data = sorted(data)
    index = (p / 100) * (len(sorted_data) - 1)
    lower = int(index)
    upper = lower + 1
    if upper >= len(sorted_data):
        return sorted_data[lower]
    frac = index - lower
    return sorted_data[lower] + frac * (sorted_data[upper] - sorted_data[lower])


def summary(data):
    return {
        "count": len(data),
        "mean": mean(data),
        "median": median(data),
        "mode": mode(data),
        "std_dev": std_dev(data),
        "min": min(data),
        "max": max(data),
        "p25": percentile(data, 25),
        "p75": percentile(data, 75),
    }
