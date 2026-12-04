class Person:
    def __init__(self, name, age, gender, id):
        self.name = name
        self.age = age
        self.gender = gender
        self.id = id


class Student(Person):
    def __init__(self,  name, age, gender, id, stId):
        super().__init__(name, age, gender, id)
        self.stId = stId

    def get_info(self):
        print(
            f"name : {self.name}\nage:{self.age}\ngender:{self.gender}\nid:{self.id}\nstId:{self.stId}"
        )


student = Student("Hossein", 24, "male", "1570638969", "123")
student.get_info()
