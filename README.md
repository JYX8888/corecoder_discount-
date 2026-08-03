# CoreCoder Demo Repository

This is a demo project used as a target for the [CoreCoder](https://github.com/JYX8888/corecoder) multi-agent collaboration system.

## Purpose

This repository serves as a controlled test environment to demonstrate and validate the CoreCoder multi-agent system's ability to:

- Analyze code and identify bugs
- Generate code fixes
- Write and run regression tests
- Perform structured code review
- Iterate through feedback loops

## Project Structure

```
corecoder-demo-repo/
├── src/
│   ├── __init__.py
│   ├── models.py              # Data models (User, Order)
│   ├── user_repository.py     # User data storage
│   ├── discount_service.py    # Discount calculation logic
│   └── user_service.py        # User management service
├── tests/
│   ├── __init__.py
│   ├── test_discount_service.py
│   └── test_user_service.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Running Tests

```bash
pip install -r requirements.txt
pytest
```

## Known Issues

This repository intentionally contains bugs for demonstration purposes. See the GitHub Issues for details on each bug and the expected fix.
