#!/usr/bin/env python3
"""
Demo script for Cortex CLI
"""

import os
import subprocess
import sys
from pathlib import Path

def run_command(cmd):
    """Run a command and print its output"""
    print(f"$ {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.stdout:
        print(result.stdout)
    if result.stderr:
        print(result.stderr, file=sys.stderr)
    print()

def main():
    print("=== Cortex CLI Demo ===\n")
    
    # Show help
    print("1. Help command:")
    run_command("ctx --help")
    
    # Add some commands
    print("2. Adding commands:")
    run_command('ctx add build-project "echo Building the project"')
    run_command('ctx add run-tests "echo Running tests" --global')
    
    # List commands
    print("3. Listing commands:")
    run_command("ctx list")
    
    # Show context awareness
    print("4. Context awareness demo:")
    print(f"Current directory: {Path.cwd()}")
    print("$ ctx run")
    print("(This would launch the TUI in an interactive environment)")
    
    print("\n=== Demo Complete ===")

if __name__ == "__main__":
    main()