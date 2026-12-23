issue = input("Issue Title: ")

def save_issue(issue):
    with open("issue_log.txt", "a") as file:
        file.write(f'{issue} \n')

save_issue(issue)

def read_issue():
        with open("issue_log.txt", "r") as file:
            content = file.read()
            return content

try:
    print(read_issue())
    

except FileNotFoundError:
    print("There is no issue log file")

else:
    print(read_issue())

finally:
    print("Code Executed")