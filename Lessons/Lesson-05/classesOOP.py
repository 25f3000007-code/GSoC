class Developer:
    def __init__(self, name, language):
        self.name = name
        self.language = language

    def introduce(self):
        print(f'My name is {self.name} and I code in {self.language}.')

dev1 = Developer("Vimocdes", "Python")
dev2 = Developer("Harsh", "Java")

dev1.introduce()
dev2.introduce()

