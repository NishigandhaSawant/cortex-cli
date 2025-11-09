import subprocess
from typing import List, Dict, Optional
from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, ListView, ListItem, Label
from textual.containers import Container


class CommandSelectionApp(App[str]):
    """A Textual app for selecting commands from a list."""
    
    CSS = """
    Screen {
        align: center middle;
    }
    
    #command-list {
        width: 80%;
        height: 80%;
        border: solid green;
    }
    
    ListItem {
        padding: 1 2;
    }
    
    ListItem:focus {
        background: darkblue;
    }
    
    #command-name {
        text-style: bold;
    }
    
    #command-detail {
        color: #888888;
    }
    """
    
    def __init__(self, commands: List[Dict]):
        super().__init__()
        self.commands = commands
    
    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(
            ListView(
                *[self.create_command_item(cmd, i) for i, cmd in enumerate(self.commands)],
                id="command-list"
            ),
        )
        yield Footer()
    
    def create_command_item(self, command: Dict, index: int) -> ListItem:
        """Create a ListItem for a command."""
        return ListItem(
            Label(f"[bold]{command['name']}[/bold]", id="command-name"),
            Label(command['command'], id="command-detail"),
            id=f"command-{index}"
        )
    
    def on_list_view_selected(self, event: ListView.Selected) -> None:
        """Handle command selection."""
        index = int(event.item.id.split("-")[-1])
        selected_command = self.commands[index]
        self.exit(selected_command['command'])


class CommandRemovalApp(App[str]):
    """A Textual app for selecting a command to remove."""
    
    CSS = """
    Screen {
        align: center middle;
    }
    
    #command-list {
        width: 80%;
        height: 80%;
        border: solid red;
    }
    
    ListItem {
        padding: 1 2;
    }
    
    ListItem:focus {
        background: darkred;
    }
    
    #command-name {
        text-style: bold;
    }
    
    #command-detail {
        color: #888888;
    }
    """
    
    def __init__(self, commands: List[Dict]):
        super().__init__()
        self.commands = commands
    
    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(
            ListView(
                *[self.create_command_item(cmd, i) for i, cmd in enumerate(self.commands)],
                id="command-list"
            ),
        )
        yield Footer()
    
    def create_command_item(self, command: Dict, index: int) -> ListItem:
        """Create a ListItem for a command."""
        context_display = f"({command['context']})" if command['context'] != 'global' else "(global)"
        return ListItem(
            Label(f"[bold]{command['name']}[/bold] {context_display}", id="command-name"),
            Label(command['command'], id="command-detail"),
            id=f"command-{index}"
        )
    
    def on_list_view_selected(self, event: ListView.Selected) -> None:
        """Handle command selection for removal."""
        index = int(event.item.id.split("-")[-1])
        selected_command = self.commands[index]
        self.exit(selected_command['name'])