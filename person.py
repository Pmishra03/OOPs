from datetime import date
class Person:
    def __init__(self, name, country, year):
        self.name = name
        self.city = country
        self.year_of_birth = year

    def cal_age(self):
        today=date.today()
        age = today.year - self.year_of_birth
        if today < date(today.year):
            age -= 1
        return age

p1 = Person("Ferdi Odilia", "France", date(1962))
print(p1.age)
print(p1.name)
print(p1.country)

    
        