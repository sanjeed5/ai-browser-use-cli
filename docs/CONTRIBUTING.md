# Contributing to Browser Use CLI

Thank you for considering contributing to Browser Use CLI! This document provides guidelines and instructions for contributing to this project.

## Development Setup

1. Fork the repository and clone your fork:
   ```bash
   git clone https://github.com/sanjeed5/browser-use-cli.git
   cd browser-use-cli
   ```

2. Install development dependencies:
   ```bash
   uv pip install -e ".[dev]"
   ```

3. Set up pre-commit hooks:
   ```bash
   pre-commit install
   ```

## Development Workflow

1. Create a new branch for your feature or bugfix:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes and commit them with clear, descriptive commit messages:
   ```bash
   git commit -m "Add feature: description of your changes"
   ```

3. Push your branch to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

4. Create a pull request from your fork to the main repository.

## Code Style

This project follows PEP 8 style guidelines. We use:
- Black for code formatting
- isort for import sorting
- flake8 for linting

Run the following commands before submitting a pull request:
```bash
black .
isort .
flake8
```

## Testing

Make sure to add tests for any new features or bug fixes. Run the tests with:
```bash
pytest
```

For testing browser functionality, use:
```bash
python -m browser_use_starter.tests.test_browser
```

## Documentation

- Update the README.md if you change any user-facing functionality
- Add docstrings to all new functions, classes, and methods
- Keep the documentation in sync with the code

## Pull Request Process

1. Ensure your code passes all tests and linting checks
2. Update the documentation if necessary
3. Make sure your PR description clearly describes the problem and solution
4. Request review from a maintainer

## Release Process

Releases are managed by the core maintainers. The process includes:
1. Updating the version in pyproject.toml
2. Creating a new release on GitHub
3. Publishing to PyPI

## Questions?

If you have any questions or need help, please open an issue or contact the maintainers.

Thank you for contributing to Browser Use CLI! 