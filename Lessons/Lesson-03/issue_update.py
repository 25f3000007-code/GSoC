issue = input("Issue Title: ")

def save_issue(issue):
    with open("issue_log.txt", "a") as file:
        file.write(f'{issue} \n')

save_issue(issue)

