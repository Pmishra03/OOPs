class Person(object):
    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber = idnumber

    def display(self):
        print(f"The Name of the employee {self.name} and his id_num is {self.idnumber}")

class Employee1(Person):
    def __init__(self, name, idnumber, salary, post):
        self.salary = salary
        self.post = post
        Person.__init__(self, name, idnumber)

    def details(self):
        print(f"The salary of the employee is {self.salary} and post is {self.post}")

class Employee2(Person):
    def __init__(self, name, idnumber, salary, post):
        self.salary = salary
        self.post = post
        Person.__init__(self, name, idnumber)

    def details(self):
        print(f"The salary of the employee is {self.salary} and post is {self.post}")

p1=Employee1("Raj", 234567890,"$100","Manager")
p2=Employee2("Akansha", 2345678213,"$200","SDE")
p1.details()
p1.display()
print(p1.name, p1.idnumber)
p2.details()
p2.display()
print(p2.name, p2.idnumber)