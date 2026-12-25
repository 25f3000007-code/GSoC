class Developer:
    
    def __init__(self, username, language):
        self.__username = username
        self.language = language

    def set_username(self, new_username):
        if new_username:
            self.__username = new_username
        else:
            print("Username can't be empty")

    def introduce(self):
        print(
            f"My username is {self.__username}, "
            f"I code in {self.language}, ")

class PythonDeveloper(Developer):
    def __init__(self, username, language, framework):
        super().__init__(username, language)
        self.framework = framework

    def show_framework(self):
        print(f'My Framework is {self.framework}')

dev1 = PythonDeveloper("Aditya","Python", "Django")

dev1.introduce()
dev1.show_framework()