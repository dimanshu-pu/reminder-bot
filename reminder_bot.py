"""Reminder Bot - Simple CLI reminder app

Features:
- Add reminders with message + date & time (YYYY-MM-DD HH:MM, 24-hour).
- List all upcoming reminders.
- Delete a reminder by its ID.
- Automatically checks every 30 seconds and shows due reminders.
- Saves reminders to reminders.json so they persist between runs.

Run with: python reminder_bot.py
"""

import json
import os
import time
from datetime import datetime
from threading import Thread, Event

DATA_FILE = "reminders.json"
STOP_EVENT = Event()


def load_reminders():
    """Load reminders from JSON file."""
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            return data
        return []
    except (json.JSONDecodeError, OSError):
        return []


def save_reminders(reminders):
    """Save reminders list to JSON file."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(reminders, f, indent=2, ensure_ascii=False)
    except OSError:
        print("WARNING: Could not save reminders to file.")


def print_banner():
    print("=" * 40)
    print(" Reminder Bot (CLI)")
    print("=" * 40)
    print("Commands:")
    print(" 1 - Add a new reminder")
    print(" 2 - Show all reminders")
    print(" 3 - Delete a reminder")
    print(" 4 - Exit")
    print("=" * 40)


def add_reminder(reminders):
    """Add a new reminder via user input."""
    message = input("Reminder message: ").strip()
    if not message:
        print("Message cannot be empty.")
        return

    print("Enter reminder time in format: YYYY-MM-DD HH:MM (24-hour)")
    print("Example: 2025-12-31 14:30")
    user_time = input("Reminder time: ").strip()

    try:
        dt = datetime.strptime(user_time, "%Y-%m-%d %H:%M")
        if dt <= datetime.now():
            print("Time must be in the future.")
            return
    except ValueError:
        print("Invalid date/time format.")
        return

    reminder_id = int(time.time() * 1000)
    reminder = {
        "id": reminder_id,
        "message": message,
        "time": dt.strftime("%Y-%m-%d %H:%M")
    }
    reminders.append(reminder)
    save_reminders(reminders)

    print(f"Reminder added with ID {reminder_id} for {reminder['time']}")


def list_reminders(reminders):
    """Display all reminders sorted by time."""
    if not reminders:
        print("No reminders set.")
        return
    sorted_reminders = sorted(reminders, key=lambda r: r["time"])
    print("\nUpcoming reminders:")
    print("-" * 40)
    for r in sorted_reminders:
        print(f"ID: {r['id']} | Time: {r['time']} | Message: {r['message']}")
    print("-" * 40)


def delete_reminder(reminders):
    """Delete a reminder by ID."""
    if not reminders:
        print("No reminders to delete.")
        return

    try:
        rid = int(input("Enter reminder ID to delete: ").strip())
    except ValueError:
        print("Invalid ID.")
        return
    before = len(reminders)
    reminders[:] = [r for r in reminders if r["id"] != rid]

    if len(reminders) == before:
        print("No reminder found with that ID.")
    else:
        save_reminders(reminders)
        print(f"Reminder {rid} deleted.")


def check_due_reminders(reminders):
    """Background loop that checks for due reminders."""
    while not STOP_EVENT.is_set():
        now = datetime.now()
        due = []

        for r in reminders:
            try:
                rt = datetime.strptime(r["time"], "%Y-%m-%d %H:%M")
                if rt <= now:
                    due.append(r)
            except ValueError:
                continue

        if due:
            print("\nBELL: You have reminder(s) due:")
            for r in due:
                print(f" -> {r['message']} (ID: {r['id']}, Time: {r['time']})")
            for r in due:
                reminders.remove(r)
            save_reminders(reminders)
            print("Type any option number and press Enter to continue.")

        for _ in range(30):
            if STOP_EVENT.is_set():
                break
            time.sleep(1)


def main():
    reminders = load_reminders()

    checker_thread = Thread(target=check_due_reminders, args=(reminders,), daemon=True)
    checker_thread.start()

    while True:
        print_banner()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_reminder(reminders)
        elif choice == "2":
            list_reminders(reminders)
        elif choice == "3":
            delete_reminder(reminders)
        elif choice == "4":
            print("Exiting Reminder Bot. Goodbye!")
            STOP_EVENT.set()
            break
        else:
            print("Invalid option, please choose 1-4.")


if __name__ == "__main__":
    main()
