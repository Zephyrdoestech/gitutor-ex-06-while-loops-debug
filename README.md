# GITutor Lesson 6 (Debugging): Fix Infinite While Loop on Skipped Items

## Task
Fix `src/filter_valid.py` where `continue` executes before incrementing `index`, causing an infinite loop whenever a negative value is encountered.
`filter_valid(values)` should return a new list containing only the non-negative (`>= 0`) values in order.

## Run Tests Locally
```bash
python -m pip install pytest
python -m pytest -q
```
