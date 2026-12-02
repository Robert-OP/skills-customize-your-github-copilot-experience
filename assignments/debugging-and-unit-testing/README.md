# 📘 Assignment: Debugging and Unit Testing in Python

## 🎯 Objective

Practice writing automated tests with `pytest`, using test failures to find bugs, and fixing code without weakening the tests. You will test ordinary inputs as well as boundary cases.

## 📝 Tasks

### 🛠️ Write Your First Unit Tests

#### Description

Read the function behavior described below and in `assignment.py`. Create a test file named `test_assignment.py` that checks each function with typical inputs.

#### Requirements

Completed program should:

- Import the functions from `assignment.py` into `test_assignment.py`
- Include at least one test for `calculate_average()`, `is_passing()`, and `count_occurrences()`
- Use clear test names and `assert` statements to check expected return values
- Run the tests with `python -m pytest -q`


### 🛠️ Find and Fix the Bugs

#### Description

Run your tests and inspect any failures. Use the failure messages and small experiments to determine which functions in `assignment.py` are behaving incorrectly, then correct the implementation.

#### Requirements

Completed program should:

- Make `calculate_average(numbers)` return the arithmetic mean, or `None` when `numbers` is empty
- Make `is_passing(score)` return `True` for scores from 60 through 100 inclusive, and `False` for scores outside that range
- Make `count_occurrences(items, target)` count elements equal to `target` without changing the target's type
- Keep the tests meaningful; do not change expected values just to make a failing test pass


### 🛠️ Test Boundary Cases

#### Description

Expand your test suite to cover boundary and edge cases. Re-run the complete suite after fixing your code.

#### Requirements

Completed program should:

- Check an empty list and a list with one number in `calculate_average()`
- Check scores of 59, 60, 100, and 101 in `is_passing()`
- Check repeated values and a target whose type differs from an element in `count_occurrences()`
- Pass all tests when run with `python -m pytest -q`
