import math
class circle:
    def __init__(self, r):
        self.r = r
    
    def area_circle(self):
        area = 3.14* self.r**2
        return area

    def permiter_circle(self):
        permiter = 2*3.14*self.r
        return permiter
r = float(input())
cir = circle(r)
A = cir.area_circle()
P = cir.permiter_circle()

print(f"The area of the circle {A} and perimeter of the cicle is {P}")