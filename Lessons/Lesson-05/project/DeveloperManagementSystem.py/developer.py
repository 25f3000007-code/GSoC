class Developer:

    platform = 'GitHub'

    def __init__(self, username, language):
        self.__username = username
        self.language = language

    def get_username(self):
        return self.__username
    
    def introduce(self):
        return (f'Username: {self.__username}\nLanguage:{self.language}\nPlatform: {self.platform}') 

    def set_username(self, name):
        if name == "":
            print("Username Can't Be Empty")
        else:
            self.__username = name

    def write_code(self):
        return f'{self.__username} writes in {self.language}'

class PythonDeveloper(Developer):
    def __init__(self, username, language, framework):
        super().__init__(username, language)
        self.framework = framework

    def write_code(self):
        return (f'{self.get_username()} writes in {self.language} and framework is {self.framework}')

    def show_framework(self):
        return (f'Framework: {self.framework}')


class JavaDeveloper(Developer):
    def __init__(self, username, language, framework):
        super().__init__(username, language)
        self.framework = framework

    def write_code(self):
        return (f'{self.get_username()} writes in {self.language} and framework is {self.framework}')

    def show_framework(self):
        return (f'Framework: {self.framework}')


def start_coding(developer):
    return developer.write_code()





    

    

    
    
