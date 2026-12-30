## Bug 1 – bug1.py
**Intended Behavior**: Read a list of student score dictionaries, assign each student a letter grade (A–F), and return a dictionary mapping student names to letter grades.
**Issue Type**: Syntax error.
**Notes**: Missing colon (`:`) at the end of the `for student in students` statement prevents Python from parsing and running the file.

## Bug 2 – bug2.py
**Intended Behavior**: Return the last `n` items of a list while preserving their original order (returning the full list if `n >= len(items)` and an empty list if `n <= 0`).
**Issue Type**: Off-by-one / loop logic issue.
**Notes**: `range(start_index, len(items) - 1)` stops one element early and always drops the final element of the list, failing for every positive `n` including `n == len(items)`.

## Bug 3 – bug3.py
**Intended Behavior**: Compute the average of numeric scores while skipping `None` values, returning `0.0` if no valid scores remain.
**Issue Type**: Runtime exception.
**Notes**: When all entries are `None` (or the input list is empty), `count` is `0`, so `total / count` raises a `ZeroDivisionError`.

## Bug 4 – bug4.js
**Intended Behavior**: Calculate the final shopping cart total by computing the item subtotal, subtracting the percentage discount, and applying sales tax to the discounted subtotal.
**Issue Type**: Logical error.
**Notes**: `discountedTotal` adds `discountAmount` instead of subtracting it (`subtotal + discountAmount`), inflating both the subtotal and the tax calculation (`95.04` instead of `77.76`).

## Bug 5 – bug5.c
**Intended Behavior**: Compute and print the exact floating-point average (`85.60`) of an array of five integer test scores.
**Issue Type**: Misuse of data types or libraries.
**Notes**: Applying `sizeof(scores)` to a decayed `const int *` parameter yields the pointer size rather than the array length, and `total / count` uses integer division before converting to `double`, truncating the fractional part.
