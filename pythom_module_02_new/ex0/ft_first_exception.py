#!/usr/bin/env python3
"""Exercise 00 - Garden operations exceptions."""


def garden_operations(error_type: str) -> None:
    """Trigger different exceptions based on input."""
    if error_type == "ValueError":
        int("abc")
    elif error_type == "ZeroDivisionError":
        _ = 1 / 0
    elif error_type == "IndexError":
        lst = [1, 2, 3]
        _ = lst[5]
    elif error_type == "KeyError":
        dct = {"a": 1}
        _ = dct["b"]
    else:
        raise ValueError("Unknown error type")