"""
Terminator Plugin: Move Terminal to New Tab
Adds a context menu item to move the current terminal to a new tab
Keybinding: Alt+T
"""

import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk
import terminatorlib.plugin as plugin
from terminatorlib.plugin import KeyBindUtil
from terminatorlib.config import Config
from terminatorlib.terminator import Terminator
from terminatorlib.translation import _

AVAILABLE = ['MoveToTab']

class MoveToTab(plugin.MenuItem):
    """Add menu item to move terminal to a new tab"""
    capabilities = ['terminal_menu']

    def __init__(self):
        """Initialize plugin and register keybinding"""
        plugin.MenuItem.__init__(self)
        self.config = Config()
        self.keyb = KeyBindUtil(self.config)

        # Register keybinding: Alt+T
        self.keyb.bindkey_check_config([
            "Move Terminal to New Tab",
            "plugin_move_to_tab",
            "<Alt>t"
        ])

        # Connect to window key-press events
        self.windows = []
        for window in Terminator().windows:
            self.windows.append(window)
            window.connect('key-press-event', self.on_keypress)

    def on_keypress(self, window, event):
        """Handle keyboard events"""
        action = self.keyb.keyaction(event)
        if action == "plugin_move_to_tab":
            # Get the currently focused terminal
            terminals = Terminator().terminals
            for terminal in terminals:
                if terminal.vte.has_focus():
                    # Check if there are multiple terminals in scope
                    if self._has_multiple_terminals_in_scope(terminal):
                        self.move_to_new_tab(None, terminal)
                    return True
        return False

    def unload(self):
        """Clean up keybindings and signal connections"""
        # Unbind keybinding
        self.keyb.unbindkey([
            "Move Terminal to New Tab",
            "plugin_move_to_tab",
            "<Alt>t"
        ])

        # Disconnect from windows
        for window in self.windows:
            try:
                window.disconnect_by_func(self.on_keypress)
            except:
                pass

    def callback(self, menuitems, menu, terminal):
        """Add 'Move to New Tab' menu item"""
        # Only show menu item if there are multiple terminals in current scope
        if not self._has_multiple_terminals_in_scope(terminal):
            return

        item = Gtk.MenuItem.new_with_label(_('Move to New Tab'))
        item.connect('activate', self.move_to_new_tab, terminal)
        menuitems.append(item)

    def _has_multiple_terminals_in_scope(self, terminal):
        """Check if there are multiple terminals in the current tab/window scope"""
        from terminatorlib.util import enumerate_descendants

        window = terminal.get_toplevel()

        # Determine the scope (current tab or window)
        if window.is_child_notebook():
            # In a tabbed environment - count terminals in current tab
            notebook = window.get_children()[0]
            page_num = notebook.page_num_descendant(terminal)
            scope = notebook.get_nth_page(page_num)
        else:
            # Not in tabs - count terminals in window
            scope = window

        # Count terminals in the scope
        _, terminals = enumerate_descendants(scope)
        return len(terminals) > 1

    def move_to_new_tab(self, widget, terminal):
        """Move the terminal to a new tab in the same window"""
        # Get the current parent container
        parent = terminal.get_parent()
        if not parent:
            return

        # Find the Window by walking up the hierarchy
        window = terminal.get_toplevel()
        if not window:
            return

        # Get the root container (should be Window's child)
        root_container = window.get_child()

        # Find or create a Notebook to hold tabs
        notebook = self._find_notebook(root_container)

        if notebook:
            # Terminal is already in a tabbed environment
            self._move_to_new_tab_in_notebook(terminal, parent, notebook)
        else:
            # No tabs yet - need to create notebook first
            self._create_notebook_and_move(terminal, parent, window, root_container)

    def _find_notebook(self, container):
        """Find a Notebook in the container hierarchy"""
        from terminatorlib.notebook import Notebook

        if isinstance(container, Notebook):
            return container

        # Check if this container has a Notebook child
        if hasattr(container, 'get_children'):
            for child in container.get_children():
                if isinstance(child, Notebook):
                    return child
                # Recurse for nested containers
                result = self._find_notebook(child)
                if result:
                    return result

        return None

    def _move_to_new_tab_in_notebook(self, terminal, parent, notebook):
        """Move terminal to a new tab in existing notebook"""
        # Remove terminal from current parent
        parent.remove(terminal)

        # Clean up parent container if it has only one child left
        # Use Terminator's built-in hoover() method
        if hasattr(parent, 'hoover'):
            parent.hoover()

        # Add terminal to new tab in notebook
        notebook.newtab(widget=terminal)

    def _create_notebook_and_move(self, terminal, parent, window, root_container):
        """Create a notebook structure and move terminal to new tab"""
        from terminatorlib.factory import Factory

        factory = Factory()

        # Create a new Notebook
        # Notebook.__init__ automatically:
        # - Removes root_container from window
        # - Adds itself (notebook) to window
        # - Adds root_container as first tab
        notebook = factory.make('Notebook', window=window)

        # Now move the terminal to a new tab
        parent.remove(terminal)
        # Clean up parent container using built-in hoover() method
        if hasattr(parent, 'hoover'):
            parent.hoover()
        notebook.newtab(widget=terminal)
