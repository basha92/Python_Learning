# Python Learning

A day-by-day collection of Python exercises and small projects. The repository records a learning path from core Python syntax to modular applications, validation workflows, automated testing, and API testing.

## Learning path

| Section | Main topics and projects |
| --- | --- |
| `Day_01`–`Day_04` | Variables, input and output, data types, functions, conditionals, loops, validation, and introductory calculators and patient applications |
| `Day_05`–`Day_08` | Collections, patient records, file handling, and JSON processing |
| `Day_09`–`Day_13` | Type conversion, classes and object-oriented programming, and continued Python exercises |
| `Day_14`–`Day_16` | CAD component and patient case validation, reporting, and framework structure |
| `Day_17`–`Day_21` | pytest fixtures, parameterized tests, and line and branch coverage |
| `Day_22`–`Day_23` | API requests and automated tests for response data, query parameters, timeouts, and error handling |
| `API_Full_Prashanth` | A larger API learning project covering requests, parameters, authentication, and tests |

Each day or group of days contains the code and, where available, a lesson README with concepts, examples, and progress notes.

## Repository layout

```text
Python_Learning/
├── Day_01/ … Day_23/       # Exercises and projects, organized by learning day
├── API_Full_Prashanth/     # API examples and test projects
├── Git_Branches.txt        # Git practice notes
├── Merge_Conflict.txt      # Merge conflict practice
├── Merge_Git_PyCharm.txt   # Git and PyCharm notes
└── Pull_Request.txt        # Pull request practice
```

Some later sections contain multiple related projects. For example, `Day_20_21` holds patient case framework exercises, while `Day_23` includes both API tests and a patient API framework.

## Getting started

Use Python 3 and run commands from the relevant project folder. To keep dependencies isolated, create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the dependencies required by the project you want to run. The API examples use the packages listed in `API_Full_Prashanth/requirements.txt`; pytest projects may also use `pytest-cov` for coverage reports.

## Running tests

Several folders are independent exercises with their own pytest configuration. Change to the project folder that contains the tests, then run:

```powershell
python -m pytest -v
```

For example, to run the Day 23 API tests:

```powershell
cd Day_23
python -m pytest tests -v
```

Some lesson notes use `-p no:cacheprovider` to disable pytest's cache plugin. Follow the instructions in the relevant day README if its project needs a particular command or working directory. API tests may need network access and a reachable test API.

To measure coverage when `pytest-cov` is installed:

```powershell
python -m pytest --cov --cov-report=term-missing
```

## Learning goals

The projects practice writing readable Python, breaking applications into modules, validating input and data, handling files and JSON, modelling real-world records, and checking behavior with automated tests. Git practice notes are included alongside the Python exercises.

## Notes

This is a personal learning repository, so examples are organized for practice and may vary in completeness and style as the topics progress. Check the README in an individual section for details about that exercise or project.
