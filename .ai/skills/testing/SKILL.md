---
name: testing
description: Use when writing, running or fixing tests, or when you must prove that code works.
note: How to write and run tests - find the project's test setup, test every change, never weaken tests.
keywords: [test, pytest, unittest, jest, vitest, mocha, xunit, nunit, coverage, tdd, spec]
enabled: true
always: false
---
# Tests

## 1. Find how the project tests
- Look for tests/ or test/, pytest.ini, [tool.pytest] in pyproject.toml, "test" script in package.json, *.Tests.csproj.
- Read 1-2 existing test files and copy their style (framework, naming, fixtures, folder).
- Test command: Python "python -m pytest" (or "python -m unittest discover"), Node "npm test", .NET "dotnet test".
- Run the tests BEFORE you change anything. Remember which already failed. Tell the user about them.

## 2. What to test
- New feature: normal case, edge cases, errors.
- Bug fix: FIRST write a test that fails because of the bug. Then fix. The test must pass now.
- Edge cases: empty input, None/null, 0, negative numbers, very long input, unicode text, missing files, duplicates, wrong types.

## 3. A good test
- One test checks one behavior. The name says which: test_total_is_zero_for_empty_cart.
- Arrange (prepare data), Act (call the code), Assert (check the result).
- Tests do not depend on each other or on run order.
- No real network, external services or user files. Use temp folders (pytest tmp_path) and fake objects.
- No uncontrolled randomness or current time. Fix the seed, pass the time in.
- Check exact values: assert result == 42, not just assert result.

Example (pytest):
def test_total_sums_prices():
    cart = Cart([Item("pen", 2.5), Item("book", 10)])
    assert cart.total() == 12.5

def test_total_is_zero_for_empty_cart():
    assert Cart([]).total() == 0

## 4. Run and fix
1. Run the new or related tests first: python -m pytest tests/test_cart.py -k total
2. Then run the whole suite.
3. A test fails? Read the assertion message. Is the code wrong or the test? Usually the code.

## NEVER
- Never delete, skip or weaken a test to make it pass.
- Never change an expected value to match buggy output.
- Never say "tests pass" without running them. Report real numbers: "12 passed, 1 failed".
