# GITutor Lesson 6 (Debugging): Fix Infinite While Loop on Skipped Items

**Topic:** While Loops · **Difficulty:** Beginner · **Language:** Python 3  
**Learning Objective:** Ensure `while` loop index variables always advance even when items are skipped with `continue`.

---

## Your Task
Inspect and fix `src/filter_valid.py` where `continue` executes before incrementing `index`, causing an infinite loop whenever a negative value is encountered.
`filter_valid(values)` should return a new list containing only the non-negative (`>= 0`) values in order.

> **Rules:** Do not hard-code test outputs, and do not modify files in `tests/` or `.github/workflows/`.

---

## Repository Structure
- `src/filter_valid.py` — Buggy starter file to debug and fix.
- `tests/test_filter_valid.py` — Automated `pytest` checks (`test_terminates_with_negative_values`, `test_keeps_non_negative_values`).
- `pytest.ini` — Pytest configuration.
- `.github/workflows/gitutor-report-results.yml` — Runs `pytest` on push and reports verified results to GITutor.

---

## Step-by-Step Instructions

### 1. Prerequisites
- **Python 3.10+** and **Git** installed on your computer.
- Your **GitHub username** linked in your GITutor **Profile** (or via **Connect GitHub**) so automated results are attributed to your account.

### 2. Clone the Repository
```bash
git clone https://github.com/Zephyrdoestech/gitutor-ex-06-while-loops-debug.git
cd gitutor-ex-06-while-loops-debug
```

### 3. Fix the Bug
Open `src/filter_valid.py` in your editor and fix `filter_valid(values)` so negative values do not cause an infinite loop.

### 4. Run Automated Tests Locally
```bash
python -m pip install pytest
python -m pytest -v
```
Confirm all tests in `tests/test_filter_valid.py` pass before committing.

### 5. Commit & Push Your Work
```bash
git status
git add src/filter_valid.py
git commit -m "Complete Lesson 6 (debug)"
git push origin main
```

### 6. Verify Your Result in GITutor
1. Open the **Actions** tab in this repository on GitHub and confirm the **GITutor Exercise Grading** workflow passes.
2. Return to GITutor (**Roadmap**, **Lesson Workspace**, or **Learner Records**) to view your verified `PASSED` submission.
3. Both the **Coding** and **Debugging** exercises for Lesson 6 must pass to reach `100%` and unlock Lesson 7.

---

## Troubleshooting
- **`python` not recognized on Windows:** Try `py -m pip install pytest` and `py -m pytest -v`.
- **Results not showing in GITutor:** Verify your GitHub username in GITutor **Profile** matches the GitHub account that pushed the commit.
- **Tests fail on GitHub Actions after passing locally:** Make sure you did not edit `tests/` or `.github/workflows/` and that you committed and pushed `src/filter_valid.py`.
