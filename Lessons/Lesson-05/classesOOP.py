class Developer:
    def __init__(self, name, motto):
        self.name = name
        self.motto = motto

    def introduce(self):
        print(f'My name is {self.name} and Motto is {self.motto}')

dev1 = Developer("Vimocdes", "To learn python and crackgsoc")
dev2 = Developer("Harsh", "To earn money")
dev1.introduce()
dev2.introduce()

