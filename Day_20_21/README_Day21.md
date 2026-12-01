# Patient_Case_Framework

A Python project for managing and validating patient case data, with a pytest test suite and code coverage reporting.

> **Current stage:** Day 21 – Pytest Code Coverage and Test Reports (Test quality)

---

## Project Structure

```
Patient_Case_Framework/
├── patients.py        # Patient case logic
├── validation.py      # Input validation logic
├── tests/             # Pytest test suite
├── htmlcov/           # Generated HTML coverage report (after running coverage)
└── README.md
```

> Adjust the structure above if your folder layout differs.

---

## Setup

Activate your virtual environment, then install the dependencies:

```bash
python -m pip install pytest pytest-cov
```

Verify the coverage plugin is installed:

```bash
python -m pip show pytest-cov
```

---

## Running the Tests

Run the full suite:

```bash
python -m pytest tests -v
```

---

## Code Coverage

Code coverage measures which parts of the source code are executed when the tests run.

```
Coverage (%) = (Executed lines / Total executable lines) × 100
```

**Important:** 100% coverage does not mean the application is defect-free. It only shows that the tests executed every measured line. Good assertions and meaningful test cases are still required.

### 1. Terminal coverage report

```bash
python -m pytest tests --cov=patients --cov=validation -v
```

| Column | Meaning |
|--------|---------|
| Name   | Source file |
| Stmts  | Executable statements |
| Miss   | Statements not executed |
| Cover  | Percentage of statements executed |

### 2. HTML coverage report

```bash
python -m pytest tests --cov=patients --cov=validation --cov-report=html
```

This creates the `htmlcov/` folder. Open the report (PowerShell):

```powershell
Start-Process .\htmlcov\index.html
```

In the report:

- **Green** – lines that were executed
- **Red** – lines that were not executed
- **Yellow** – partially executed branches (depending on report settings)

### 3. Branch coverage

Line coverage does not show whether both sides of a decision were tested. For example:

```python
def check_age(age):
    if age >= 18:
        return "Adult"
    return "Minor"
```

A test using only `age = 25` runs the "Adult" path but never the "Minor" path. Branch coverage detects this.

```bash
python -m pytest tests --cov=patients --cov=validation --cov-branch --cov-report=term-missing
```

Look for the **Branch** and **BrPart** columns in the output.

### 4. Finding missing lines

```bash
python -m pytest tests --cov=validation --cov-report=term-missing
```

The **Missing** column lists the line numbers your tests did not execute, e.g. `18-20, 27, 35`. Inspect those lines and decide whether additional tests are needed.

> Do not add tests just to raise the percentage. Add tests that check meaningful behaviour.

---

## Command Cheat Sheet

| Goal | Command |
|------|---------|
| Run tests | `python -m pytest tests -v` |
| Line coverage | `python -m pytest tests --cov=patients --cov=validation -v` |
| HTML report | `python -m pytest tests --cov=patients --cov=validation --cov-report=html` |
| Branch coverage | `python -m pytest tests --cov=patients --cov=validation --cov-branch --cov-report=term-missing` |
| Missing lines | `python -m pytest tests --cov=validation --cov-report=term-missing` |

---

## Day 21 Exercises

- [x] **Exercise 1:** Install `pytest-cov`, run the full suite with coverage, record total coverage
- [x] **Exercise 2:** Generate the HTML report, inspect green/red lines, note unexecuted lines
- [x] **Exercise 3:** Find at least two meaningful untested paths in `validation.py`, add tests with assertions or exception checks, re-run the suite, compare coverage
- [x] **Exercise 4:** Use `--cov-branch`, find one `if/else` decision and confirm both outcomes are executed

### Improving coverage (Exercise 3 workflow)

1. Understand what the untested code is supposed to do
2. Create a test input that reaches that path
3. Add an assertion or exception check
4. Run the full suite again
5. Compare the coverage result

---

## Mini Project: Patient Validation Coverage Report

Fill in the results from your own test run:

| Item | Your result |
|------|-------------|
| Total tests | |
| Tests passed | |
| Tests failed | |
| `patients.py` coverage | |
| `validation.py` coverage | |
| Total coverage | |
| Untested lines | |
| New tests added | |

This report serves as practice documenting test evidence.

---

## Knowledge Check (Day 21)

| Question | Answer |
|----------|--------|
| What does code coverage measure? | How much of the code ran during tests |
| Does 90% line coverage prove the app is defect-free? | No – a line can run without all its outcomes being checked |
| Which option checks that both outcomes of a decision were tested? | Branch coverage |
| Which command creates an HTML coverage report? | `python -m pytest --cov-report=html` |

---

## Completion Tracker

- [x] Install pytest-cov
- [x] Run tests with line coverage
- [x] Generate and inspect HTML report
- [x] Identify untested lines
- [x] Add tests for at least two meaningful paths
- [x] Run branch coverage
- [x] Complete the knowledge check
- [x] Save the coverage report and notes

**Progress: 8/8**

---

## Resources

- [pytest-cov documentation](https://pytest-cov.readthedocs.io/)
- [Coverage.py documentation](https://coverage.readthedocs.io/)
- [pytest documentation](https://docs.pytest.org/)