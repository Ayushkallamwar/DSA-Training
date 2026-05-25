#
class Student:
    def __init__(self):
        print("Default Constructor")

    def show(self):
        print("I am in show")

s = Student();
s.show();











#

class Student:
    def __init__(self):
        print("Default Constructor")

    def __init__(self,a):
        print(a)
    def __init__(self,a,b):
        print(a,b)

    def show(self):
        print("I am in show")

s = Student(11,22);
s.show();