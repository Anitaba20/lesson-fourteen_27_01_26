import pickle


class Student:
    def __init__(self, name, age, country):
        self.name = name
        self.age = age
        self.country = country

    def __str__(self):
        return f"{self.name} is {self.age} years old and lives in {self.country}"


# student1 = Student(name="John", age=20, country="USA")
#
# subor = open("student.pkl", "wb")
# pickle.dump(student1, subor)
