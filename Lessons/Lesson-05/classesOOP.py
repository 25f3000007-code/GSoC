class Developer:
    platform = "GitHub"

    def __init__(self, name, language):
        self.name = name
        self.language = language

    def introduce(self):
        print(
            f"My name is {self.name}, "
            f"I code in {self.language}, "
            f"and I use {self.platform}.")

dev1 = Developer("Aditya", "Python")
dev2 = Developer("Harsh", "Java")

dev1.introduce()
dev2.introduce()

dev1.platform = "GitLab"
dev1.introduce()
dev2.introduce()

