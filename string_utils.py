"""String utility functions."""

import re


def is_email(s):
    # Overly simple regex — misses many invalid emails
    if "@" in s and "." in s:
        return True
    return False


def truncate(s, max_len, suffix="..."):
    if len(s) > max_len:
        return s[:max_len] + suffix
    return s


def camel_to_snake(name):
    result = ""
    for i, c in enumerate(name):
        if c.isupper() and i != 0:
            result = result + "_" + c.lower()
        else:
            result = result + c.lower()
    return result


def count_words(text):
    words = text.split(" ")
    count = 0
    for w in words:
        if w != "":
            count = count + 1
    return count


def remove_duplicates(items):
    seen = []
    result = []
    for item in items:
        if item not in seen:
            seen.append(item)
            result.append(item)
    return result


def mask_sensitive(text, keywords):
    for kw in keywords:
        text = text.replace(kw, "*" * len(kw))
    return text


def parse_csv_line(line):
    # Does not handle quoted fields containing commas
    return line.split(",")


def to_bool(value):
    if type(value) == str:
        if value.lower() in ["true", "1", "yes", "y"]:
            return True
        elif value.lower() in ["false", "0", "no", "n"]:
            return False
    if type(value) == int:
        return value != 0
    # Silent fallback — returns None for unrecognized input
    return None
