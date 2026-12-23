from pathlib import Path


ISSUE_FILE = Path(__file__).resolve().parents[3] / "issue.txt"


def read_issues():
    try:
        with ISSUE_FILE.open("r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return "There is no log file yet"


def add_issue(name):
    name = name.strip()
    if not name:
        return "Issue cannot be empty"

    with ISSUE_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{name}\n")
    return "Issue added successfully"


def get_menu_choice():
    try:
        return int(input("1. Add Issue\n2. View Issue\n3. Exit\n"))
    except ValueError:
        print("Wrong Input")
        return None


def main():
    print("===== ISSUE LOG MANAGER =====")
    choice = 0

    while choice != 3:
        choice = get_menu_choice()
        if choice == 1:
            issue = input("Enter the issue label: ")
            print(add_issue(issue))
            print("\n-----------")
        elif choice == 2:
            print(read_issues())
            print("\n----------------")
        elif choice == 3:
            print("\nExiting...\n")
        elif choice is not None:
            print("\nInvalid Choice\n")


if __name__ == "__main__":
    main()
