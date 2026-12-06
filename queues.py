"""Three simple queue implementations for the Customer Service Ticket Buffer.

Rules used by all three (the assumptions for the report):
  - enqueue on a full queue  -> returns False (overflow, queue is not changed)
  - dequeue on an empty queue -> returns None  (underflow)
  - capacity must be at least 1, otherwise ValueError
  - 'moves' counts how many element copies/pointer updates were done (operation cost)
"""


class ShiftingQueue:
    """Array queue: front is always index 0, so dequeue shifts everything left -> O(n)."""
    name = "Shifting array"

    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self.items = [None] * capacity
        self.size = 0
        self.moves = 0

    def enqueue(self, x):
        if self.size == self.capacity:
            return False
        self.items[self.size] = x
        self.size += 1
        self.moves += 1
        return True

    def dequeue(self):
        if self.size == 0:
            return None
        x = self.items[0]
        for i in range(1, self.size):      # shift left: this loop is the O(n) part
            self.items[i - 1] = self.items[i]
            self.moves += 1
        self.size -= 1
        self.items[self.size] = None
        self.moves += 1
        return x

    def view(self):
        return list(self.items)


class CircularQueue:
    """Array queue with front index + size; indexes wrap using modulo -> O(1)."""
    name = "Circular array"

    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self.items = [None] * capacity
        self.front = 0
        self.size = 0          # tracking size tells us "full" from "empty"
        self.moves = 0

    def enqueue(self, x):
        if self.size == self.capacity:
            return False
        rear = (self.front + self.size) % self.capacity
        self.items[rear] = x
        self.size += 1
        self.moves += 1
        return True

    def dequeue(self):
        if self.size == 0:
            return None
        x = self.items[self.front]
        self.items[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        self.moves += 1
        return x

    def view(self):
        return list(self.items)


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedQueue:
    """Linked list with head and tail pointers -> O(1). Capacity is enforced to mimic a fixed buffer."""
    name = "Linked queue"

    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self.head = None
        self.tail = None
        self.size = 0
        self.moves = 0

    def enqueue(self, x):
        if self.size == self.capacity:
            return False
        node = Node(x)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1
        self.moves += 1
        return True

    def dequeue(self):
        if self.size == 0:
            return None
        x = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        self.moves += 1
        return x

    def view(self):
        out, n = [], self.head
        while n:
            out.append(n.value)
            n = n.next
        return out


QUEUES = {"shifting": ShiftingQueue, "circular": CircularQueue, "linked": LinkedQueue}
