# AI Usage Log

## Entry 1 - Week 1 Lab
- Tool: Antigravity AI Assistant (Gemini); VS Code GitHub Copilot setup handled separately
- What I asked: Write a Python function `average(grades)` that returns the average of a list of numbers, then verify it with `pytest`.
- What it gave me: An initial one-line implementation (`return sum(grades) / len(grades)`).
- What was wrong or missing: It had no check for an empty list (`[]`), so `test_empty_list` crashed with `ZeroDivisionError: division by zero` instead of returning `0` as required by the lab.
- How I checked it: Ran `python -m pytest test_grades.py` against `test_normal_list`, `test_single_grade`, and `test_empty_list`, observed the failure on `[]`, added `test_decimal_average` (`average([88, 91]) == 89.5`), and re-ran `python -m pytest -v test_grades.py` until all 4 tests passed.
- What I changed: Added an empty-list guard (`if not grades: return 0`) and a docstring in `grades.py`, and added `test_decimal_average` to `test_grades.py`.
