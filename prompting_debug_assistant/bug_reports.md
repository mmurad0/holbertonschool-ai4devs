## Bug Report - bug1.py
- **Summary**: Syntax error stops the script from running.
- **Root Cause**: Missing colon after `if len(numbers) == 0`.
- **Resolution**: AI suggestion: added the colon. Manual edits: none.
- **Lesson Learned**: Read the line number in a `SyntaxError` and check the punctuation there.

## Bug Report - bug2.py
- **Summary**: Only the first number is added to the sum.
- **Root Cause**: `return total` was indented inside the loop. A `total<0` check also wrongly returned 0 for negative sums.
- **Resolution**: AI suggestion: moved `return total` after the loop and removed the check. Manual edits: none.
- **Lesson Learned**: In Python, indentation changes what the code does.

## Bug Report - bug3.py
- **Summary**: Crashes on a missing user or a missing email.
- **Root Cause**: `users[user_id]` raises `KeyError`, and calling `.lower()` on `None` raises `AttributeError`.
- **Resolution**: AI suggestion: used `users.get(user_id)` and returned `None` for missing data. Manual edits: none.
- **Lesson Learned**: Validate data before using it.

## Bug Report - bug4.py
- **Summary**: `IndexError` while summing a list.
- **Root Cause**: `range(len(numbers) + 1)` goes one index too far. A `total<0` check also wrongly returned 0 for negative sums.
- **Resolution**: AI suggestion: used `range(len(numbers))` and removed the check. Manual edits: none.
- **Lesson Learned**: The last valid index is `len(list) - 1`.

## Bug Report - bug5.js
- **Summary**: The loop reads past the end of the array.
- **Root Cause**: Condition `i <= numbers.length` instead of `i < numbers.length`.
- **Resolution**: AI suggestion: changed `<=` to `<`. Manual edits: none.
- **Lesson Learned**: Correct output does not prove the code is correct.

## Bug Report - bug6.c
- **Summary**: Out-of-bounds array read.
- **Root Cause**: Condition `i <= count` accesses `numbers[5]`, which does not exist.
- **Resolution**: AI suggestion: changed to `i < count`. Manual edits: none.
- **Lesson Learned**: C does not check array bounds, so loop limits need care.
