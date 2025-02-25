# Testing Guide for Browser Use CLI

This guide will help you verify if the Browser Use CLI tool will work properly on your system. Follow these steps to check all prerequisites and test the functionality.

## Prerequisites Verification

First, let's check if your system meets all the requirements:

1. Clone the repository and navigate to the project directory:
   ```bash
   git clone https://github.com/sanjeed5/browser-use-cli.git
   cd browser-use-cli
   ```

2. Run the verification script:
   ```bash
   python -m browser_use_starter.verify_setup
   ```

   This script will check:
   - Python version (3.11+ required)
   - UV package manager installation
   - Required dependencies
   - Chrome browser installation
   - Google API key configuration
   - Playwright browsers installation

3. If any checks fail, follow the instructions provided by the script to fix the issues.

## Setting Up Your Environment

If the verification script identified missing components, follow these steps:

1. Install Python 3.11+ if needed (download from [python.org](https://www.python.org/downloads/))

2. Install UV package manager (recommended):
   ```bash
   curl -sSf https://install.python-uv.org | python3
   ```

3. Install Chrome browser if needed (download from [google.com/chrome](https://www.google.com/chrome/))

4. Install the package and run the setup:
   ```bash
   uv pip install -e .
   browser-setup
   ```
   
   The setup command will:
   - Check for required dependencies and install them if needed
   - Verify Chrome browser installation
   - Set up your Google API key
   - Install Playwright browsers

## Testing Browser Automation

Once all prerequisites are met, you can test if the browser automation works:

1. Run the browser test script:
   ```bash
   python -m browser_use_starter.test_browser
   ```

   This script will:
   - Open Chrome browser
   - Navigate to example.com
   - Get the title of the page
   - Close the browser

2. If the test is successful, you'll see a success message with the result.

## Testing the Full Application

If the browser test works, you can try the full application:

1. Run the agent with a simple task:
   ```bash
   python -m browser_use_starter.agent "Go to google.com and search for 'hello world'"
   ```

2. Or use the installed CLI command (if you installed with `-e`):
   ```bash
   browser-task "Go to google.com and search for 'hello world'"
   ```

3. Try running in headless mode:
   ```bash
   browser-task --headless "Go to google.com and search for 'hello world'"
   ```

## Troubleshooting

If you encounter issues:

1. **Missing dependencies**: Run `browser-setup` to install all required packages.

2. **API key issues**: Make sure your Google API key is valid. You can update it by running `browser-setup` again.

3. **Browser issues**: Ensure Chrome is installed and can be launched from the command line.

4. **Playwright issues**: If you encounter browser automation issues, try reinstalling Playwright browsers:
   ```bash
   playwright install
   ```

5. **Debug mode**: Run with the `--debug` flag to see more detailed logs:
   ```bash
   browser-task --debug "Your task here"
   ```

6. **Check logs**: Look for log files in your user directory for more information.

## Reporting Issues

If you continue to experience problems after following this guide, please report the issue with:

1. Your operating system and version
2. Python version (`python --version`)
3. Error messages or logs
4. Steps to reproduce the issue

---

By following this guide, you should be able to verify if the Browser Use CLI tool will work properly on your system. 