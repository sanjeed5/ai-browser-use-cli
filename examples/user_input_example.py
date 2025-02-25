"""
Example demonstrating how to use the custom user input functionality.

This example shows how the agent can ask the user for input during browser automation,
which is useful for scenarios like entering OTPs, CAPTCHAs, or making decisions.

Usage:
    python examples/user_input_example.py
"""

import asyncio
from browser_use import Agent, Browser, BrowserConfig
from langchain_google_genai import ChatGoogleGenerativeAI
from browser_use_starter.custom_actions import create_controller
from browser_use_starter.config import DEFAULT_MODEL, MAX_RETRIES
from dotenv import load_dotenv
import os

# Load environment variables (for API keys)
load_dotenv()

async def main():
    # Define a task that will require user input
    task = """
    Go to https://example.com and then ask the user what website they want to visit next.
    Navigate to that website. If the website requires any login or authentication,
    ask the user for their credentials. After visiting the website, ask the user if they
    want to continue browsing or exit.
    """
    
    # Initialize LLM using the model from config.py
    llm = ChatGoogleGenerativeAI(
        model=DEFAULT_MODEL,  # Use the model from config.py
        max_retries=MAX_RETRIES,  # Use the max retries from config.py
    )
    
    # Create browser configuration
    browser_config = BrowserConfig(
        headless=False,
        disable_security=True
    )
    
    # Create browser with the configuration
    browser = Browser(config=browser_config)
    
    # Create controller with custom actions
    controller = create_controller()
    
    # Create and run agent with custom controller
    agent = Agent(
        task=task,
        llm=llm,
        browser=browser,
        controller=controller
    )
    
    try:
        print("Running browser task with user input capability...")
        result = await agent.run()
        print("\nTask completed successfully!")
        print(f"Result: {result}")
    finally:
        # Make sure to close the browser
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main()) 