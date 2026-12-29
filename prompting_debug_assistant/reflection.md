# Reflection on AI-Assisted Debugging

## Introduction
In this project I prepared six buggy snippets in Python, JavaScript and C, used an AI assistant to diagnose them, and tested the suggested fixes. The goal was to learn when AI helps with debugging and when I need to check its work.

## AI Strengths
The easiest bugs for the AI were the ones with a clear, local cause. In bug4.py, `range(len(numbers) + 1)` goes one step too far, and in bug6.c the condition `i <= count` reads outside the array. The fixes were small, for example changing `i <= count` to `i < count`. The AI also explained why bug5.js still printed the correct maximum: comparing `undefined > maxVal` is false. This was useful because running the code alone would not reveal the problem.

## AI Weaknesses
The AI was not always right. At first it said that bug1.py had no bug, although the file was missing a colon after `if len(numbers) == 0`. It then suggested adding a second bug, which had to be removed later. This showed me that a confident answer can be wrong. The hardest problem was not in the snippets but in the automatic checker. It failed with return code 1 and no message, so the AI could only guess. Its suggestions about line counts and file locations did not solve it.

My trust level is therefore medium. I trust an explanation more when I can confirm it by running the code, and much less when the AI has no error message or source code to work from.

## Human Role
I had to provide the screenshots, terminal output and file contents, because the AI could not see my system by itself. I ran the tests, noticed when the correction still failed, and decided to keep investigating and to ask for help. Human judgment is also needed to decide what the code should do. In bug3.py, returning `None` for a missing user is a design choice; another program might need to raise an error instead.

## Conclusion
AI made finding and explaining the code bugs faster, but it made some parts slower when we followed guesses. In real projects I would use it as a debugging partner: ask for an explanation, apply one change at a time, test it, and keep the original code until the fix is confirmed. Good evidence matters more than a quick answer. When a tool gives no information, the best step is to contact someone who can see how it works. The developer remains responsible for the final result.
