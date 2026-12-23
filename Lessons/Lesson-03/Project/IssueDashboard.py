def read_issue():
    try:
        with open("issue.txt", "r") as file:
            out = file.read()
    except FileNotFoundError:
        return ("There is No Log File Yet")
    else:
        return out

def add_issue(name):
    try:
        with open("issue.txt", "a") as file:
            file.write(f'{name}\n')
    except FileNotFoundError:
        return("There is no file yet")
    else:
        return ("Issue added succesfully")


print("===== ISSUE LOG MANAGER =====")

choice = 0
    
while choice != 3:
    
    try:
        choice = int(input("1. Add Issue\n2. View Issue\n3. Exit\n"))
        if choice == 1:
            issue = input("Enter the issue label: ")
            print("Add Issue Selected\n")
            print(add_issue(issue))
            print("\n-----------")
        elif choice == 2:
            print("View Issue Selected")
            print(read_issue())
            print("\n----------------")
        elif choice == 3:
            print("\nExiting...\n")
        else:
            print("\nInvalid Choice\n")
    except ValueError:
        print("Wrong Input")
    
