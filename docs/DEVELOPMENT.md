# Development Guide for Browser Use CLI

This document provides detailed information for developers working on the Browser Use CLI project.

## Project Structure

```
browser-use-cli/
├── README.md                 # User documentation
├── CHANGELOG.md              # Version history and changes
├── pyproject.toml            # Package configuration
├── requirements.txt          # Package dependencies reference
├── .env.example              # Example environment variables
├── .gitignore                # Git ignore file
├── docs/                     # Documentation directory
│   ├── TESTING.md            # Testing documentation
│   ├── CONTRIBUTING.md       # Contributor guidelines
│   └── DEVELOPMENT.md        # This file
├── scripts/                  # Scripts directory
│   ├── test_installation.sh  # Unix installation test
│   └── test_installation.bat # Windows installation test
└── browser_use_starter/      # Main package
    ├── __init__.py           # Package initialization
    ├── agent.py              # Main agent implementation
    ├── config.py             # Configuration management
    ├── utils.py              # Utility functions
    ├── setup_browsers.py     # Browser setup utilities
    ├── verify_setup.py       # Installation verification
    └── tests/                # Test directory
        ├── __init__.py       # Test package initialization
        ├── test_browser.py   # Browser testing
        └── test_config.py    # Configuration testing
```

## Key Components

### agent.py
The main entry point for the application. Handles command-line arguments, initializes the browser agent, and executes tasks.

### config.py
Manages configuration settings, API keys, and environment variables. Provides utilities for accessing and storing configuration.

### utils.py
Contains utility functions used throughout the application, including browser interaction helpers, logging utilities, and more.

### setup_browsers.py
Handles the installation and setup of browser dependencies, particularly Playwright browsers.

### verify_setup.py
Verifies that all dependencies and configurations are correctly set up for the application to run.

## Development Environment Setup

1. Create a virtual environment:
   ```bash
   uv venv --python 3.11
   source .venv/bin/activate  # On Unix/macOS
   .venv\Scripts\activate     # On Windows
   ```

2. Install the package in development mode:
   ```bash
   uv pip install -e .
   ```

3. Install development dependencies:
   ```bash
   uv pip install black isort flake8 pytest
   ```

## Adding New Features

When adding new features:

1. Create a new branch for your feature
2. Add tests for your feature in the appropriate test file
3. Update documentation as needed
4. Ensure your code passes all linting checks
5. Submit a pull request

## Browser Interaction

The application uses the `browser-use` package for browser automation. Key concepts:

- Browser tasks are defined as natural language instructions
- The LLM (Gemini) interprets these instructions and generates browser actions
- Playwright executes the browser actions

When modifying browser interaction code:
- Test thoroughly with different browsers (Chrome is the primary target)
- Consider both headless and non-headless modes
- Test with various screen sizes and configurations

## API Key Management

API keys are stored securely in the user's configuration directory. The `config.py` module provides functions for retrieving and storing API keys.

When working with API keys:
- Never commit API keys to the repository
- Use the provided utilities in `config.py` for key management
- Test with your own API keys during development

## Debugging

For debugging:
- Use the `--debug` flag to enable debug logging
- Check logs in the user's configuration directory
- Use the browser's developer tools for browser-related issues

## Performance Considerations

- Minimize unnecessary browser actions
- Use headless mode when visual feedback isn't needed
- Consider caching results when appropriate
- Profile code for performance bottlenecks

## Security Considerations

- Validate all user input
- Use secure storage for API keys
- Be cautious with browser automation on sensitive sites
- Consider privacy implications of browser automation

## Release Process

1. Update version in pyproject.toml
2. Update CHANGELOG.md with changes
3. Create a new release on GitHub
4. Publish to PyPI using the CI/CD pipeline 