# Terminator Move to Tab Plugin

A [Terminator](https://gnome-terminator.org/) plugin that allows you to move terminals from splits to new tabs with a simple keyboard shortcut or context menu.

## Features

- **Keyboard Shortcut**: Press `Alt+T` to move the focused terminal to a new tab
- **Context Menu**: Right-click and select "Move to New Tab"
- **Smart Visibility**: Menu item only appears when there are multiple terminals in the current scope
- **Automatic Cleanup**: Properly collapses empty split panes after moving terminals
- **Tab Support**: Works seamlessly with existing tabs and creates tabs when needed
- **Customizable Keybinding**: Change the keybinding in Terminator's Preferences UI

## Installation

1. **Download the plugin:**
   ```bash
   mkdir -p ~/.config/terminator/plugins
   cd ~/.config/terminator/plugins
   wget https://raw.githubusercontent.com/djkz/terminator-move-to-tab/main/move_to_tab.py
   ```

2. **Enable the plugin:**
   - Open Terminator
   - Right-click → Preferences → Plugins
   - Check the box next to "MoveToTab"
   - Click Close

3. **Restart Terminator** (or reload the plugin)

## Usage

### Using the Keyboard Shortcut

1. Split your terminal (`Ctrl+Shift+E` for vertical or `Ctrl+Shift+O` for horizontal split)
2. Focus the terminal you want to move
3. Press `Alt+T`
4. The terminal moves to a new tab!

### Using the Context Menu

1. Right-click on the terminal you want to move
2. Select "Move to New Tab"
3. The terminal moves to a new tab!

### Customizing the Keybinding

1. Right-click → Preferences → Keybindings
2. Find "Move Terminal to New Tab" in the list
3. Click on the current keybinding
4. Press your desired key combination
5. The new keybinding is saved automatically

## How It Works

The plugin:
- Detects the current terminal's parent container
- Removes the terminal from its current split pane
- Creates a new tab (or uses existing tabs)
- Moves the terminal to the new tab
- Automatically cleans up empty containers using Terminator's built-in `hoover()` method

## Requirements

- Terminator terminal emulator
- Python 3.x
- GTK 3.0

## Troubleshooting

### Plugin doesn't appear in the Plugins menu

- Check that the file is in `~/.config/terminator/plugins/`
- Ensure the file is named `move_to_tab.py`
- Check file permissions: `chmod 644 ~/.config/terminator/plugins/move_to_tab.py`
- Restart Terminator

### Keybinding doesn't work

- Make sure the plugin is enabled in Preferences → Plugins
- Check for keybinding conflicts in Preferences → Keybindings
- Verify the keybinding shows as "Move Terminal to New Tab" in the list

### Menu item doesn't appear

The "Move to New Tab" menu item only appears when:
- There are multiple terminals in the current tab/window scope
- You have at least 2 split terminals in the active tab

This is intentional - moving a single terminal to a new tab doesn't make sense.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

MIT License - feel free to use and modify as needed.

## Credits

Developed using Claude Code and systematic debugging practices.

## See Also

- [Terminator Documentation](https://gnome-terminator.readthedocs.io/)
- [Terminator Plugin API](https://gnome-terminator.readthedocs.io/en/latest/plugins.html)
