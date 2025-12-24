# Contributing to Mass SMS Django

Thank you for interest in contributing!

## Code of Conduct

- Be respectful and inclusive
- Focus on code, not people
- Help others learn

## How to Contribute

### Reporting Issues

1. Check existing issues first
2. Provide clear title and description
3. Include steps to reproduce
4. Provide expected vs actual behavior
5. Include Django and Python versions

### Submitting PRs

1. Fork repository
2. Create feature branch: `git checkout -b feature/description`
3. Make focused changes
4. Run tests: `pytest`
5. Run linting: `black . && flake8 . && isort .`
6. Submit PR with description

## Development Standards

- **Code Style**: Black for formatting
- **Linting**: Flake8 for quality
- **Import Sorting**: isort for organization
- **Type Hints**: Use where appropriate
- **Tests**: Pytest for testing
- **Documentation**: Docstrings for functions

## Commit Message Format

```
<type>: <subject>

<body>
```

Types: feat, fix, docs, style, refactor, test, chore

Example:
```
feat: Add SMS rate limiting

Implement rate limiting on SMS sending endpoint.
```

## Setup Development Environment

```bash
# Clone and setup
git clone https://github.com/lordjson8/mass-sms-django.git
cd mass-sms-django
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run tests
pytest

# Format code
black .
isort .
flake8 .
```

## Testing

```bash
# Run all tests
pytest

# Run specific test
pytest apps/accounts/tests.py

# Run with coverage
pytest --cov=apps
```

## Pull Request Process

1. Update documentation if needed
2. Add tests for new features
3. Ensure all tests pass
4. Update CHANGELOG.md
5. Submit PR for review

Thank you for contributing! 🙌
