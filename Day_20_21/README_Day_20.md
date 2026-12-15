# Day 20: Advanced pytest Parameterization and Test Design

## Overview

- **Status:** Completed
- **Project:** `Patient_Case_Framework`
- **Python:** 3.13.0
- **pytest:** 9.2.0
- **Final result:** 21 passed in 0.17 seconds

Day 20 focused on using pytest parameterization and fixtures to test multiple valid and invalid patient records. The goal was to reduce repeated test code and improve input coverage.

## Topics covered

### 1. Parameterizing tests

Used `@pytest.mark.parametrize` to run the same test with different input values.

```python
@pytest.mark.parametrize("age", [1, 2, 119, 120])
def test_valid_age(age):
    ...
```

Pytest runs the test once for each supplied value.

### 2. Parameterizing fixtures

Used fixture parameters with `params` and `request.param` to create test data.

```python
@pytest.fixture(params=["Aaron", "Kevin", "Sam"])
def patient_with_valid_name(request):
    return Patient(1001, request.param, 45, "Knee Replacement")
```

Each parameter creates a separate test case.

### 3. Valid and invalid input tests

Created tests for:
- Valid patient records
- Valid names
- Valid age values
- Invalid patient records
- Invalid ages
- Invalid patient IDs
- Invalid surgery types

### 4. Boundary-value testing

Tested valid age values `1`, `2`, `119`, and `120`, and invalid values `0`, `-1`, `121`, and `150`.

This checks values at and around the allowed limits.

### 5. Pytest markers

Used markers to group tests:
- `valid`
- `valid_patient`
- `negative`
- `cad`
- `smoke`

Examples:

```powershell
python -m pytest -m valid -v
python -m pytest -m negative -v
python -m pytest -m "valid or valid_patient" -v
```

Register marker names in `pytest.ini` to avoid unknown-marker warnings.

## Project structure

```text
Patient_Case_Framework/
├── patients.py
├── validation.py
├── pytest.ini
└── tests/
    ├── conftest.py
    ├── test_patient.py
    └── test_invalid.py
```

`../API_Full_Prashanth/conftest.py` contains reusable fixtures. The test modules use those fixtures to create patient records and check validation behaviour.

## Final test results

Command:

```powershell
python -m pytest tests -v
```

Environment:
- Windows
- Python 3.13.0
- pytest 9.2.0

Final output:

```text
collected 21 items

tests/test_invalid.py::test_invalid_patient PASSED
tests/test_invalid.py::test_invalid_age[0] PASSED
tests/test_invalid.py::test_invalid_age[-1] PASSED
tests/test_invalid.py::test_invalid_age[121] PASSED
tests/test_invalid.py::test_invalid_age[150] PASSED
tests/test_invalid.py::test_invalid_id[1001] PASSED
tests/test_invalid.py::test_invalid_id[10.5] PASSED
tests/test_invalid.py::test_invalid_id[] PASSED
tests/test_invalid.py::test_invalid_surgery[] PASSED
tests/test_invalid.py::test_invalid_surgery[   ] PASSED
tests/test_invalid.py::test_invalid_surgery[None] PASSED
tests/test_patient.py::test_valid_patients[valid_patient0] PASSED
tests/test_patient.py::test_valid_patients[valid_patient1] PASSED
tests/test_patient.py::test_valid_patients[valid_patient2] PASSED
tests/test_patient.py::test_valid_name[Aaron] PASSED
tests/test_patient.py::test_valid_name[Kevin] PASSED
tests/test_patient.py::test_valid_name[Sam] PASSED
tests/test_patient.py::test_valid_age[1] PASSED
tests/test_patient.py::test_valid_age[2] PASSED
tests/test_patient.py::test_valid_age[119] PASSED
tests/test_patient.py::test_valid_age[120] PASSED

21 passed in 0.17s
```

### Test summary

| Test area | Passed |
|---|---:|
| Invalid patient details | 1 |
| Invalid age values | 4 |
| Invalid patient IDs | 3 |
| Invalid surgery types | 3 |
| Valid patient records | 3 |
| Valid names | 3 |
| Valid age boundaries | 4 |
| **Total** | **21** |

## Key learnings

1. `@pytest.mark.parametrize` lets one test function check many input values.
2. Fixture parameterization creates a separate test case for each fixture parameter.
3. A test can request a fixture by using its name as a function argument.
4. Boundary-value tests check values at the limits and just outside them.
5. Markers help run a selected group of tests.
6. Running the full suite checks that the test modules work together.

## Commands used

Run all tests:

```powershell
python -m pytest tests -v
```

Run valid tests:

```powershell
python -m pytest -m valid -v
```

Run negative tests:

```powershell
python -m pytest -m negative -v
```

Run both valid marker groups:

```powershell
python -m pytest -m "valid or valid_patient" -v
```

## Completion checklist

- [x] Create parameterized tests for valid names.
- [x] Create parameterized tests for valid ages.
- [x] Test valid patient records through a parameterized fixture.
- [x] Test invalid ages.
- [x] Test invalid patient IDs.
- [x] Test invalid surgery types.
- [x] Run the full test suite.
- [x] Confirm all 21 tests pass.

## Day 20 outcome

**Day 20 completed.** The full test suite passed with 21 tests in 0.17 seconds.

**Next topic:** Day 21, pytest coverage and test reports.
