
class Node:
        def __init__(self, datax, datay):
            self.x = datax  # Store data
            self.y = datay
            self.next = None  # Pointer to the next node

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    # Insert at the end (acts like a queue)
    def push(self, x, y):
        node = Node(x,y)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    # Remove from the front (FIFO behavior)
    def pop(self):
        if self.head is None:
            return None  # List is empty

        temp = self.head
        self.head = self.head.next

        # If the list is now empty, reset the tail
        if self.head is None:
            self.tail = None

        return temp

    # Check if the list is empty
    def is_empty(self):
        return self.head is None

