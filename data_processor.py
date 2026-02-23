"""Data processing utilities."""

import csv
import statistics


def load_csv(filepath):
    rows = []
    f = open(filepath, "r")
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)
    f.close()
    return rows


def filter_rows(rows, column, value):
    result = []
    for r in rows:
        if r[column] == value:
            result.append(r)
    return result


def compute_stats(numbers):
    if len(numbers) == 0:
        return {}

    return {
        "count": len(numbers),
        "sum": sum(numbers),
        "min": min(numbers),
        "max": max(numbers),
        "mean": sum(numbers) / len(numbers),
        "median": statistics.median(numbers),
        "stdev": statistics.stdev(numbers) if len(numbers) > 1 else 0,
    }


def group_by(rows, column):
    groups = {}
    for row in rows:
        key = row[column]
        if key not in groups:
            groups[key] = []
        groups[key].append(row)
    return groups


def flatten(nested_list):
    # Recursive flatten without depth limit
    flat = []
    for item in nested_list:
        if type(item) == list:
            flat.extend(flatten(item))
        else:
            flat.append(item)
    return flat


def deduplicate(items):
    seen = []
    result = []
    for item in items:
        if item not in seen:
            seen.append(item)
            result.append(item)
    return result


def safe_divide(numerator, denominator):
    if denominator == 0:
        return None
    return numerator / denominator


def parse_int_list(raw):
    nums = []
    for x in raw:
        try:
            nums.append(int(x))
        except:
            pass
    return nums
