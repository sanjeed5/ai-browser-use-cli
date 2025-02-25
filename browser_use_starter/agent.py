from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from browser_use import Agent
import asyncio
import argparse
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    max_retries=5,
)

async def run_task(task):
    agent = Agent(
        task=task,
        llm=llm,
    )
    result = await agent.run()
    print(result)

def main():
    parser = argparse.ArgumentParser(description="Run browser automation tasks from the command line")
    parser.add_argument("task", nargs="?", default=None, help="The task to perform in the browser")
    args = parser.parse_args()
    
    # If no task is provided via CLI, use the default example task
    task = args.task or "Go to google.com, search for trains from Mangalore to Bangalore on 22nd feb 2025."
    
    asyncio.run(run_task(task))

if __name__ == "__main__":
    main() 