issue = input("Issue Title: ")

with open("issue_log.txt", "a") as file:
   file.write(f'{issue} \n')

