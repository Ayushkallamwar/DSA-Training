class Stack:
    def __init__(self):
        self.stack = []

    def push(self, x):
        self.stack.append(x)

    def pop(self):
        if not self.isEmpty():
            return self.stack.pop()
        return None

    def isEmpty(self):
        return len(self.stack) == 0


class Queue:
    def __init__(self):
        self.queue = []

    def insert(self, x):
        self.queue.append(x)

    def delete(self):
        if not self.isEmpty():
            return self.queue.pop(0)
        return None

    def isEmpty(self):
        return len(self.queue) == 0

    def display(self):
        print("Queue:", self.queue)


# Reverse function
def reverseQueue(q):
    st = Stack()

    # Step 1: move all elements from queue → stack
    while not q.isEmpty():
        st.push(q.delete())

    # Step 2: move back from stack → queue
    while not st.isEmpty():
        q.insert(st.pop())


# Driver code
if __name__ == "__main__":
    q = Queue()

    n = int(input("Enter number of elements: "))
    for i in range(n):
        ele = int(input("Enter element: "))
        q.insert(ele)

    print("\nOriginal Queue:")
    q.display()

    reverseQueue(q)

    print("\nReversed Queue:")
    q.display()