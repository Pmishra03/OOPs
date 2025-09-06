class Dog(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        print(f"Hi i am {self.name} and i am {self.age}  years old and i am {self.colour} in colour " )



class cat(Dog):
    def __init__(self, name, age, colour):
        super().__init__(name , age) 
        self.colour = colour


t = cat("juli",4,"black")
t.speak()