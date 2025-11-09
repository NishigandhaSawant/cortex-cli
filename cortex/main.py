import os
import subprocess
import typer
from pathlib import Path
from typing import List, Optional

from cortex.config import load_commands, save_commands
from cortex.logic import filter_commands
from cortex.tui import CommandSelectionApp, CommandRemovalApp

app = typer.Typer()


@app.command()
def add(name: str, command: str, global_: bool = typer.Option(False, "--global", help="Add as a global command")):
    """
    Add a new command to the cortex database.
    
    Args:
        name: A short, human-readable name for the command
        command: The full shell command to run
        global_: If True, the command will be available in all directories
    """
    # Determine context
    context = "global" if global_ else str(Path.cwd())
    
    # Load existing commands
    commands = load_commands()
    
    # Add new command
    new_command = {
        "name": name,
        "command": command,
        "context": context
    }
    commands.append(new_command)
    
    # Save commands
    save_commands(commands)
    
    # Print confirmation
    typer.echo(f"[bold green]+[/bold green] Added command: [cyan]{name}[/cyan]")


@app.command()
def run():
    """
    Launch the interactive TUI to select and run a command.
    """
    # Get current directory
    current_dir = Path.cwd()
    
    # Load all commands
    all_commands = load_commands()
    
    # Filter commands based on context
    valid_commands = filter_commands(all_commands, current_dir)
    
    if not valid_commands:
        typer.echo("No commands available for this context.")
        return
    
    # Launch TUI for command selection
    tui_app = CommandSelectionApp(valid_commands)
    selected_command = tui_app.run()
    
    if selected_command:
        typer.echo(f"Executing: {selected_command}")
        # Execute the selected command
        subprocess.run(selected_command, shell=True)


@app.command()
def list():
    """
    List all commands, grouped by their context.
    """
    # Load all commands
    commands = load_commands()
    
    if not commands:
        typer.echo("No commands found.")
        return
    
    # Group commands by context
    contexts = {}
    for command in commands:
        context = command["context"]
        if context not in contexts:
            contexts[context] = []
        contexts[context].append(command)
    
    # Print commands grouped by context
    for context, cmds in contexts.items():
        context_name = "Global Commands" if context == "global" else f"Context: {context}"
        typer.echo(f"\n[bold]{context_name}[/bold]")
        typer.echo("-" * len(context_name))
        
        for cmd in cmds:
            typer.echo(f"  [cyan]{cmd['name']}[/cyan]: {cmd['command']}")


@app.command()
def remove():
    """
    Launch the interactive TUI to select and remove a command.
    """
    # Load all commands
    commands = load_commands()
    
    if not commands:
        typer.echo("No commands found.")
        return
    
    # Launch TUI for command selection
    tui_app = CommandRemovalApp(commands)
    selected_command_name = tui_app.run()
    
    if selected_command_name:
        # Remove the selected command
        updated_commands = [cmd for cmd in commands if cmd["name"] != selected_command_name]
        save_commands(updated_commands)
        typer.echo(f"[bold green]+[/bold green] Removed command: [cyan]{selected_command_name}[/cyan]")


if __name__ == "__main__":
    app()