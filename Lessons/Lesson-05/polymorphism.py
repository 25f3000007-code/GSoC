class PythonDeveloper:
    def write_code(self):
        print("Writing Python code")


class JavaDeveloper:
    def write_code(self):
        print("Writing Java code")


def start_coding(developer):
    developer.write_code()


dev1 = PythonDeveloper()
dev2 = JavaDeveloper()

start_coding(dev1)
start_coding(dev2)