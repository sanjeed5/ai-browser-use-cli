# Browser Use Starter

A CLI tool for browser automation tasks using LLMs.

## Installation

### Prerequisites

- Python 3.11 or higher
- pip

### Setup

1. Clone this repository:
   ```
   git clone https://github.com/yourusername/browser-use-starter.git
   cd browser-use-starter
   ```

2. Create a `.env` file with your API keys:
   ```
   GOOGLE_API_KEY=your_google_api_key_here
   ```

3. Install the package globally:
   ```
   pip install -e .
   ```

## Usage

Once installed, you can run browser tasks from anywhere in your terminal:

```bash
# Run with a specific task
browser-task "Go to google.com and search for the weather in New York"

# Run with the default example task
browser-task
```

## Examples

Here are some example tasks you can try:

- `browser-task "Go to amazon.com and search for wireless headphones under $100"`
- `browser-task "Go to youtube.com and find the most popular video about machine learning"`
- `browser-task "Go to wikipedia.org and find information about the Eiffel Tower"`

## License

MIT
