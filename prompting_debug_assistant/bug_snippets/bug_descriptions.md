## Bug 1 - bug1.py
**Intended Behavior**: Calculate and return the average of a list of numbers, rounded to two decimal places. Return `0` if the list is empty.
**Issue Type**: Syntax error.
**Notes**: Missing a colon (`:`) at the end of the `if len(numbers) == 0` statement, causing Python to fail before execution.

## Bug 2 - bug2.py
**Intended Behavior**: Calculate and return the sum of all numbers in a list.
**Issue Type**: Logical error.
**Notes**: The `return total` statement is indented inside the `for` loop, so the function stops and returns after adding only the first number (`58`) instead of the full sum (`110`).

## Bug 3 - bug3.py
**Intended Behavior**: Look up a user by ID in a dictionary and return their email address in lowercase.
**Issue Type**: Runtime exception.
**Notes**: Raises an `AttributeError` when `email` is `None` (calling `.lower()` on `None`) and a `KeyError` when `user_id` does not exist in `user_database`.

## Bug 4 - bug4.py
**Intended Behavior**: Compute and return the sum of all elements in a list of integers.
**Issue Type**: Off-by-one / loop logic issue.
**Notes**: The loop uses `range(len(numbers) + 1)` instead of `range(len(numbers))`, causing an `IndexError` when attempting to access `numbers[len(numbers)]`.

## Bug 5 - bug5.js
**Intended Behavior**: Find and return the largest number in an array.
**Issue Type**: Off-by-one / loop logic issue.
**Notes**: The loop uses `i <= numbers.length` instead of `i < numbers.length`, accessing `undefined` on the last iteration.

## Bug 6 - bug6.c
**Intended Behavior**: Calculate and print the sum of a 5-element integer array.
**Issue Type**: Off-by-one / out-of-bounds array access.
**Notes**: The loop uses `i <= 5` instead of `i < 5`, reading past the end of `numbers[5]` (undefined behavior).
