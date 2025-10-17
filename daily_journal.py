# daily_journal.py
import os
from datetime import datetime

FILENAME = "journal.txt"

def add_entry():
    """Add a new daily journal entry"""
    date = datetime.now().strftime("%Y-%m-%d")
    title = input("Enter title: ")
    content = input("Write your journal entry:\n")

    with open(FILENAME, "a") as file:
        file.write(f"\nDate: {date}\nTitle: {title}\n{content}\n{'-'*40}\n")

    print("\n Entry added successfully!\n")


def view_entries():
    """View all journal entries"""
    if not os.path.exists(FILENAME) or os.path.getsize(FILENAME) == 0:
        print("No entries found.\n")
        return

    print("\n===== Your Journal Entries =====\n")
    with open(FILENAME, "r") as file:
        print(file.read())


def search_entry():
    """Search for a specific entry by date"""
    if not os.path.exists(FILENAME):
        print("No journal found.\n")
        return

    search_date = input("Enter date (YYYY-MM-DD): ")
    found = False

    with open(FILENAME, "r") as file:
        lines = file.readlines()

    print(f"\n Searching entries for {search_date}...\n")
    for i in range(len(lines)):
        if search_date in lines[i]:
            found = True
            print("".join(lines[i:i+4]))
            print("-" * 40)

    if not found:
        print("No entry found for that date.\n")


def delete_entry():
    """Delete an entry by date"""
    if not os.path.exists(FILENAME):
        print("No journal found.\n")
        return

    search_date = input("Enter date to delete (YYYY-MM-DD): ")
    with open(FILENAME, "r") as file:
        lines = file.readlines()

    new_lines = []
    skip = False

    for line in lines:
        if search_date in line:
            skip = True
            continue
        if skip and line.strip() == "-"*40:
            skip = False
            continue
        if not skip:
            new_lines.append(line)

    with open(FILENAME, "w") as file:
        file.writelines(new_lines)

    print("Entry deleted successfully (if existed).\n")


def main():
    while True:
        print("====== Daily Journal ======")
        print("1. Add New Entry")
        print("2. View All Entries")
        print("3. Search Entry by Date")
        print("4. Delete Entry")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            add_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            search_entry()
        elif choice == "4":
            delete_entry()
        elif choice == "5":
            print("Keep journaling daily!\n")
            break
        else:
            print("Invalid choice! Try again.\n")


if __name__== -"main_":
    main()
