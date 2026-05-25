# 1. SINGLE INHERITANCE

class A:
    def showA(self):
        print("I am in class A")
class B(A):    
    def showB(self):
        print("I am in class B")

if __name__ == '__main__':
    print("Single Inheritance Output:")
    obj = B()
    obj.showA()
    obj.showB()




# 2. MULTILEVEL INHERITANCE

class A:
    def showA(self):
        print("I am in class A")
class B(A):    
    def showB(self):
        print("I am in class B")
class C(B):    
    def showC(self):
        print("I am in class C")

if __name__ == '__main__':
    print("\nMultilevel Inheritance Output:")
    obj = C()
    obj.showA()
    obj.showB()
    obj.showC()




# 3. MULTIPLE INHERITANCE

class A:
    def showA(self):
        print("I am in class A")
class B:
    def showB(self):
        print("I am in class B")
class C(A, B):      
    def showC(self):
        print("I am in class C")

if __name__ == '__main__':
    print("\nMultiple Inheritance Output:")
    obj = C()
    obj.showA()
    obj.showB()
    obj.showC()





# 4. HIERARCHICAL INHERITANCE

class A:
    def showA(self):
        print("I am in class A")
class B(A):     
    def showB(self):
        print("I am in class B")
class C(A):     
    def showC(self):
        print("I am in class C")

if __name__ == '__main__':
    print("\nHierarchical Inheritance Output:")
    obj1 = B()
    obj1.showA()
    obj1.showB()

    obj2 = C()
    obj2.showA()
    obj2.showC()




# 5. HYBRID INHERITANCE

class A:
    def showA(self):
        print("I am in class A")
class B(A):     
    def showB(self):
        print("I am in class B")
class C(A):     
    def showC(self):
        print("I am in class C")
class D(B, C):      
    def showD(self):
        print("I am in class D")

if __name__ == '__main__':
    print("\nHybrid Inheritance Output:")
    obj = D()
    obj.showA()
    obj.showB()
    obj.showC()
    obj.showD()