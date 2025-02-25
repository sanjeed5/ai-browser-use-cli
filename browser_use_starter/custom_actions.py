"""
Browser Use CLI - Custom Actions
This module contains custom actions for the browser agent.
"""

from browser_use import Controller, ActionResult, Browser
from rich.prompt import Prompt
from rich.console import Console

# Initialize console for rich output
console = Console()

def create_controller():
    """
    Create and configure a controller with custom actions.
    
    Returns:
        Controller: A configured controller with custom actions.
    """
    # Initialize the controller
    controller = Controller()
    
    # Register custom actions
    
    @controller.action('Ask user for input')
    def ask_user(question: str) -> str:
        """
        Ask the user for input during browser automation.
        
        This is useful for scenarios where the agent needs user input,
        such as entering OTPs, CAPTCHAs, or making decisions.
        
        Args:
            question (str): The question to ask the user
            
        Returns:
            ActionResult: The user's response
        """
        console.print(f"\n[bold blue]Agent needs your input:[/bold blue]")
        console.print(f"[yellow]{question}[/yellow]")
        
        # Get user input with a nice prompt
        answer = Prompt.ask("Your response")
        
        # Return the result in the format expected by the agent
        return ActionResult(extracted_content=answer)
    
    @controller.action('Confirm with user')
    def confirm_with_user(message: str) -> str:
        """
        Ask the user to confirm an action.
        
        Args:
            message (str): The message to show the user
            
        Returns:
            ActionResult: "yes" or "no" based on user's response
        """
        console.print(f"\n[bold blue]Agent needs confirmation:[/bold blue]")
        console.print(f"[yellow]{message}[/yellow]")
        
        # Get user confirmation
        answer = Prompt.ask("Confirm? (yes/no)", choices=["yes", "no"], default="yes")
        
        # Return the result in the format expected by the agent
        return ActionResult(extracted_content=answer)
    
    @controller.action('Enter sensitive information')
    def enter_sensitive_info(prompt: str) -> str:
        """
        Ask the user to enter sensitive information like passwords or OTPs.
        The input will be hidden while typing.
        
        Args:
            prompt (str): The prompt explaining what information is needed
            
        Returns:
            ActionResult: The sensitive information entered by the user
        """
        console.print(f"\n[bold blue]Agent needs sensitive information:[/bold blue]")
        console.print(f"[yellow]{prompt}[/yellow]")
        
        # Get sensitive input with hidden characters
        answer = Prompt.ask("Enter information", password=True)
        
        # Return the result in the format expected by the agent
        return ActionResult(extracted_content=answer)
    
    return controller 