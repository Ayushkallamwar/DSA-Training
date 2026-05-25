import sys


class GetNode:
    def __init__(self):
        self.data = None
        self.next = None


class Stack:
    def __init__(self):
        self.top = None



    # Push operation
    def push(self):
        data = int(input("Enter data: "))

        newNode = GetNode()
        newNode.data = data

        newNode.next = self.top
        self.top = newNode

        print(data, "pushed into stack")



    # Pop operation
    def pop(self):
        if self.top == None:
            print("Stack Underflow")
        else:
            temp = self.top
            self.top = self.top.next

            print(temp.data, "popped from stack")



    # Peek operation
    def peek(self):
        if self.top == None:
            print("Stack is empty")
        else:
            print("Top element is:", self.top.data)



    # Display stack
    def display(self):
        if self.top == None:
            print("Stack is empty")
        else:
            ptr = self.top

            while ptr != None:
                print(ptr.data)
                ptr = ptr.next

            


if __name__ == "__main__":

    obj = Stack()

    while True:

        print("\n1. Push")
        print("2. Pop")
        print("3. Peek")
        print("4. Display")
        print("0. Exit")

        n = int(input("Enter your choice: "))

        if n == 1:
            obj.push()

        elif n == 2:
            obj.pop()

        elif n == 3:
            obj.peek()

        elif n == 4:
            obj.display()

        elif n == 0:
            sys.exit(0)

        else:
            print("Invalid choice")