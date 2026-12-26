class Developer:
    def __init__(self, username, language):
        self.username = username
        self.language = language
        
    def writeCode(self):
        print(f"Writing {self.language} Code")

class PythonDeveloper(Developer):
    def __init__(self, username, language):
        super().__init__(username, language)

    def writeCode(self):
        print(f"Writing {self.language} Code")

class JavaDeveloper(Developer):
    def __init__(self, username, language):
        super().__init__(username, language)

    def writeCode(self):
        print(f"Writing {self.language} Code")

def start_coding(developer):
    return developer.writeCode()

dev1 = PythonDeveloper("Aditya", 'Python')
dev2 = JavaDeveloper("Harsh", "Java")
dev3 = Developer("Rahul", "Generic")

start_coding(dev1)
start_coding(dev2)
start_coding(dev3)