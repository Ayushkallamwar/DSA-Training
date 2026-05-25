import sys

# Node class
class GetNode:
    def __init__(self, data):
        self.data = data
        self.link = None


# Queue class
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Enqueue operation
    def enqueue(self):
        data = int(input("Enter data: "))
        new_node = GetNode(data)

        # If queue is empty
        if self.front is None:
            self.front = self.rear = new_node
        else:
            self.rear.link = new_node
            self.rear = new_node

        print(data, "is inserted into queue")

    # Dequeue operation
    def dequeue(self):

        if self.front is None:
            print("Queue is empty")
        else:
            temp = self.front
            self.front = self.front.link

            # If queue becomes empty
            if self.front is None:
                self.rear = None

            print(temp.data, "is deleted from queue")

    # Display queue
    def traverse(self):

        if self.front is None:
            print("Queue is empty")
        else:
            ptr = self.front

            print("Front -> ", end="")

            while ptr is not None:
                print(ptr.data, end=" -> ")
                ptr = ptr.link

            print("Rear")

    # Peek operation
    def peek(self):

        if self.front is None:
            print("Queue is empty")
        else:
            print("Front element is:", self.front.data)

    # Queue size
    def length(self):

        count = 0
        ptr = self.front

        while ptr is not None:
            count += 1
            ptr = ptr.link

        print("Queue size is:", count)


# Main program
obj = Queue()

if __name__ == '__main__':

    while True:

        print("\n1. Enqueue")
        print("2. Dequeue")
        print("3. Traverse")
        print("4. Peek")
        print("5. Length")
        print("0. Exit")

        n = int(input("Enter your choice: "))

        if n == 1:
            obj.enqueue()

        elif n == 2:
            obj.dequeue()

        elif n == 3:
            obj.traverse()

        elif n == 4:
            obj.peek()

        elif n == 5:
            obj.length()

        elif n == 0:
            sys.exit()

        else:
            print("Invalid choice")