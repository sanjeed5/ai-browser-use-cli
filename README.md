# Browser Use CLI

A command-line tool for browser automation tasks using LLMs.

## Prerequisites

- Python 3.11 or higher (required by browser-use)
- Google Chrome browser
- Google API key (get one from https://aistudio.google.com/apikey)
- `uv` package manager (recommended)

## Installation

### Using PyPI (recommended)

You can install `browser-use-cli` directly from PyPI using `uv`:

```bash
uv install browser-use-cli
```

### Manual Installation

If you prefer to install from the source, follow these steps:
1. Clone this repository:
   ```bash
   git clone https://github.com/sanjeed5/browser-use-cli.git
   cd browser-use-cli
   ```

2. Install `uv` if you don't have it already:
   ```bash
   curl -sSf https://install.python-uv.org | python3
   ```

3. Create and activate a virtual environment (recommended):
   ```bash
   uv venv --python 3.11
   # For Mac/Linux:
   source .venv/bin/activate
   # For Windows:
   .venv\Scripts\activate
   ```

4. Install the package:
   
   Using uv (recommended):
   ```bash
   uv pip install -e .
   ```
   
   Or using pip:
   ```bash
   pip install -e .
   ```

5. Run the setup command to configure your environment:
   ```bash
   browser-setup
   ```
   
   This will:
   - Check for required dependencies and install them if needed
   - Verify Chrome browser installation
   - Set up your Google API key
   - Install Playwright browsers

## Getting a Google API Key

To use this application, you need a Google API key for the Gemini model:

1. Visit [https://aistudio.google.com/apikey](https://aistudio.google.com/apikey)
2. Create a new API key
3. Add the API key to your `.env` file or enter it when prompted

## Testing Installation

To verify if the installation will work properly on your system or someone else's laptop, we've provided testing tools:

### Quick Verification

Run the verification script to check all prerequisites:

```bash
python -m browser_use_starter.verify_setup
```

### Complete Installation Test

For a comprehensive test that verifies all components:

- On Unix/macOS:
  ```bash
  chmod +x scripts/test_installation.sh
  ./scripts/test_installation.sh
  ```

- On Windows:
  ```
  scripts\test_installation.bat
  ```

For detailed testing instructions, see [docs/TESTING.md](docs/TESTING.md).

## Usage

Once installed, you can run browser tasks from anywhere in your terminal:

```bash
# Run with a specific task
browser-task "Go to google.com and search for the weather in New York"

# Run with the default example task
browser-task

# Run in headless mode (browser not visible)
browser-task --headless "Go to google.com and search for the weather"

# Enable debug logging
browser-task --debug "Your task here"

# Add content from a text file to the task prompt
browser-task "Research climate change" --file research_questions.txt
```

### Direct Module Execution

You can also run the agent module directly:

```bash
# Using uv (recommended)
uv run -m browser_use_starter.agent "Compare the price of gpt-4o and DeepSeek-V3"

# Using python
python -m browser_use_starter.agent "Compare the price of gpt-4o and DeepSeek-V3"

# Without specifying a task (uses default example)
python -m browser_use_starter.agent
```

## Examples

Here are some example tasks you can try:

- `browser-task "Go to amazon.com and search for wireless headphones under $100"`
- `browser-task "Go to youtube.com and find the most popular video about machine learning"`
- `browser-task "Go to wikipedia.com and find information about the Eiffel Tower"`
- `browser-task "Compare the price of gpt-4o and DeepSeek-V3"`
- `browser-task "Research the latest AI developments" --file ai_research_topics.txt`

### User Interaction Examples

Try these examples that demonstrate the user interaction capabilities:

- `browser-task "Go to a website that requires login and ask me for credentials"`
- `browser-task "Search for a product on Amazon and ask me if I want to add it to cart"`
- `browser-task "Go to a banking website and ask me for OTP when required"`

You can also run our dedicated example script:

```bash
python examples/user_input_example.py
```

## Environment Variables

Create a `.env` file in the root directory with the following variables:

```
GOOGLE_API_KEY=your_api_key_here
```

The application will prompt you to enter the API key if it's not found in the environment variables.

## Features

- Automatic dependency checking and installation
- Chrome browser detection
- Secure API key management
- Seamless browser automation using LLMs
- Headless mode support
- Detailed logging
- File input support for complex tasks
- **User interaction capabilities** - Allow the agent to ask for input during tasks

## Configuration

API keys are stored securely in your user configuration directory:
- Linux/macOS: `~/.config/browser-use-cli/api_keys.env`
- Windows: `%USERPROFILE%\.config\browser-use-cli\api_keys.env`

### Model Configuration

The application uses the `gemini-2.0-flash` model by default, which provides a good balance of performance and speed. This configuration is defined in `browser_use_starter/config.py` and can be modified if needed:

```python
# LLM settings
DEFAULT_MODEL = "gemini-2.0-flash"
MAX_RETRIES = 5
```

## Using File Input

The `--file` parameter allows you to provide additional context or instructions from a text file. This is particularly useful for:

- Complex research tasks with multiple questions
- Detailed instructions that would be cumbersome to type in the command line
- Reusable templates for common tasks
- Structured data that needs to be processed during the browser task

When you use the `--file` parameter, the content of the specified file is appended to your task prompt with a clear separator. The AI model will use this additional context to better understand and execute your task.

Example file content (`research_questions.txt`):
```
Please answer the following questions in your research:
1. What are the latest developments in the field?
2. Who are the key researchers or organizations?
3. What are the potential applications?
4. What ethical considerations are being discussed?
```

Command:
```bash
browser-task "Research quantum computing" --file research_questions.txt
```

## User Interaction Features

The Browser Use CLI supports user interaction during browser automation tasks. This is particularly useful for scenarios where the agent needs user input, such as:

- Entering OTPs (One-Time Passwords)
- Solving CAPTCHAs
- Providing login credentials
- Making decisions during the automation process

### Available User Interaction Functions

The agent can use the following functions to interact with the user:

1. **Ask for input** - Prompts the user with a question and waits for their response
   ```python
   # Example: Ask the user which website to visit next
   result = await agent.run_action("Ask user for input", {"question": "What website would you like to visit next?"})
   ```

2. **Confirm action** - Asks the user to confirm before proceeding with an action
   ```python
   # Example: Confirm before making a purchase
   result = await agent.run_action("Confirm with user", {"message": "Should I proceed with the purchase?"})
   ```

3. **Enter sensitive information** - Securely collects sensitive information like passwords (input is hidden)
   ```python
   # Example: Ask for OTP
   result = await agent.run_action("Enter sensitive information", {"prompt": "Please enter the OTP sent to your phone"})
   ```

The agent will automatically determine when to use these functions based on the task description and the current state of the browser.

## Troubleshooting

- Make sure Google Chrome is installed on your system
- Ensure all required packages are installed
- Check that your Google API key is valid and has access to the Gemini model
- If you encounter issues, refer to the [Browser Use documentation](https://docs.browser-use.com/quickstart)

## License

MIT
