# sample-python-app

A simple Python project for testing a code review agent.

## Modules

- **calculator.py** – Basic arithmetic operations
- **user_manager.py** – In-memory user management with CRUD and authentication
- **file_utils.py** – File read/write and JSON helpers
- **data_processor.py** – CSV loading, filtering, statistics, and data utilities

## Known Issues (for code review testing)

This project intentionally contains several code quality issues:

- No zero-division guard in `calculator.divide()`
- Weak password hashing (MD5) in `user_manager`
- Files opened without context managers (`with` statement)
- Bare `except` clauses
- `is_active == True` instead of `is_active`
- Inefficient deduplication using list instead of set
- Missing type hints and docstrings
- No input validation in several functions

## Running Tests

```bash
pip install -r requirements.txt
pytest tests/ -v
```
