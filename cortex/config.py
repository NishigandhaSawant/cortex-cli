import json
import os
from pathlib import Path
from typing import List, Dict, Any


def get_config_path() -> Path:
    """Get the path to the cortex config directory."""
    config_dir = Path.home() / ".config" / "cortex"
    config_dir.mkdir(parents=True, exist_ok=True)
    return config_dir


def get_commands_file_path() -> Path:
    """Get the path to the commands.json file."""
    return get_config_path() / "commands.json"


def load_commands() -> List[Dict[str, Any]]:
    """Load commands from the JSON file."""
    commands_file = get_commands_file_path()
    
    if not commands_file.exists():
        # Create an empty commands file if it doesn't exist
        initial_data = {"commands": []}
        save_commands(initial_data["commands"])
        return initial_data["commands"]
    
    try:
        with open(commands_file, "r") as f:
            data = json.load(f)
            return data.get("commands", [])
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_commands(commands: List[Dict[str, Any]]) -> None:
    """Save commands to the JSON file."""
    commands_file = get_commands_file_path()
    data = {"commands": commands}
    
    with open(commands_file, "w") as f:
        json.dump(data, f, indent=2)