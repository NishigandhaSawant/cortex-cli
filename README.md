# Cortex CLI (ctx)

A context-aware command-line utility for managing project-specific commands.

## Overview

Cortex solves a core developer problem: managing and finding project-specific shell commands. Developers have hundreds of useful commands (to run databases, deploy, run tests) that are scattered in notes or history. Most are useless outside their specific project.

Cortex is a smart command-runner that understands what project the user is in and only shows them the commands relevant to that project.

## Installation

```bash
pip install .
```

## Usage

### Adding Commands

```bash
# Add a project-specific command (based on current directory)
ctx add "run-local-db" "docker compose up -d postgres"

# Add a global command (available in all directories)
ctx add "find-big-files" "du -h . | sort -rh | head -n 10" --global
```

### Running Commands

```bash
# Launch the interactive TUI to select and run a command
ctx run
```

### Listing Commands

```bash
# List all commands, grouped by context
ctx list
```

### Removing Commands

```bash
# Launch the interactive TUI to select and remove a command
ctx remove
```

## How It Works

Cortex stores all commands in a JSON file at `~/.config/cortex/commands.json`. Each command has:
- A name
- The actual command to run
- A context (project directory path or "global")

When you run `ctx run`, Cortex filters commands based on your current directory, showing only relevant commands.