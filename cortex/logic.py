import os
from pathlib import Path
from typing import List, Dict, Optional


def filter_commands(commands: List[Dict], current_dir: Optional[Path] = None) -> List[Dict]:
    """
    Filter commands based on the current directory context.
    
    A command is valid if:
    1. It's a global command (context == "global")
    2. Its context matches the current directory exactly
    3. Its context is a parent directory of the current directory
    
    Args:
        commands: List of command dictionaries
        current_dir: Current working directory (defaults to os.getcwd())
        
    Returns:
        List of filtered command dictionaries
    """
    if current_dir is None:
        current_dir = Path.cwd()
    
    valid_commands = []
    
    for command in commands:
        context = command.get("context", "")
        
        # Global commands are always valid
        if context == "global":
            valid_commands.append(command)
            continue
            
        # Check if context is a valid path
        try:
            context_path = Path(context)
            
            # Exact match
            if context_path == current_dir:
                valid_commands.append(command)
                continue
                
            # Parent directory check (Python 3.10+)
            if current_dir.is_relative_to(context_path):
                valid_commands.append(command)
                continue
                
        except Exception:
            # Skip invalid paths
            continue
    
    return valid_commands