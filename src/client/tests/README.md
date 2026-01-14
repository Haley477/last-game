<!Copyright 2025 SERNTEAM.>

# Clientside Unit Tests

## Requirements

Ensure you've installed Pytest and any other necessary packages, as found under
**src/requirements.txt** (at this repo root).

## Running Tests

All tests can be run from anywhere within the `last-game` repository, by running the following
from any terminal:

```bash
pytest .
```

Specific unit tests can be run by calling them by file name, then test suite (if one is specified),
then by name, where each segment is separated by double colons (`::`).
For example, to run **items_test.py**: `TestInventory.test_init`, you would run the following:

```bash
pytest src/client/tests/items_test.py::TestInventory::test_init
```

## Writing Tests

Any class whose name starts with `Test`, and methods and functions starting with `test_`,
will automagically be noted by Pytest and added to any future test suites.

Beyond that, use Python's `assert <statement>[, message]` keyword to make assertions.

Make sure you test a wide variety of cases, reaching both normal use and as many edge cases
as you can conceive.
