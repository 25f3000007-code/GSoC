from developer import Developer, PythonDeveloper, JavaDeveloper, start_coding

python_dev = PythonDeveloper(
    "Aditya", "Python", "Django"
)

java_dev = JavaDeveloper(
    "Harsh", "Java", "Spring"
)

print(python_dev.introduce())
print(start_coding(python_dev))
print(python_dev.show_framework())

print(java_dev.introduce())
print(start_coding(java_dev))
print(java_dev.show_framework())

python_dev.set_username("Vimicodes")
print(python_dev.get_username())

python_dev.set_username("")
print(python_dev.get_username())