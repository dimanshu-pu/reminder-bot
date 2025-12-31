# Reminder Bot

A simple command-line reminder application built in Python. Set reminders with messages and specific dates/times, and the bot will notify you when it's time!

## Features

- **Add Reminders**: Create reminders with custom messages and specific date-time
- **List Reminders**: View all upcoming reminders sorted by time
- **Delete Reminders**: Remove reminders by their ID
- **Persistent Storage**: Reminders are saved to a JSON file and persist between sessions
- **Background Monitoring**: Bot checks every 30 seconds for due reminders and notifies you
- **24-Hour Format**: Uses YYYY-MM-DD HH:MM time format

## Installation

1. Clone the repository:
```bash
git clone https://github.com/dimanshu-pu/reminder-bot.git
cd reminder-bot
```

2. Make sure you have Python 3.6+ installed

## Usage

Run the bot:
```bash
python reminder_bot.py
```

### Commands

- **Option 1**: Add a new reminder
- **Option 2**: Show all reminders
- **Option 3**: Delete a reminder
- **Option 4**: Exit

### Example

```
========================================
 Reminder Bot (CLI)
========================================
Commands:
 1 - Add a new reminder
 2 - Show all reminders
 3 - Delete a reminder
 4 - Exit
========================================
Choose an option (1-4): 1
Reminder message: Study for exam
Enter reminder time in format: YYYY-MM-DD HH:MM (24-hour)
Example: 2025-12-31 14:30
Reminder time: 2025-12-31 18:00
Reminder added with ID 1735689234000 for 2025-12-31 18:00
```

## How It Works

1. **Data Storage**: All reminders are stored in `reminders.json`
2. **Background Thread**: A daemon thread checks for due reminders every 30 seconds
3. **Notifications**: When a reminder is due, it displays a message and removes it from the list
4. **User Interface**: Simple menu-driven CLI for easy interaction

## Files

- `reminder_bot.py`: Main bot application
- `reminders.json`: Data file (auto-created on first run)

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Project Type

This is a **hackathon project** - a simple, efficient reminder application perfect for learning Python, threading, file I/O, and JSON handling.

## License

MIT License - Feel free to use this project for learning and educational purposes.

## Author

Created as a hackathon project for Launchly Project Sprint
