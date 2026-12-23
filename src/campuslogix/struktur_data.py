class Node:
    def __init__(self, key, value=None):
        self.key, self.value, self.next = key, value, None


class LinkedList:
    def __init__(self):
        self.head = self.tail = None
        self.size = 0

    def append(self, data):
        node = Node(data)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def __iter__(self):
        cur = self.head
        while cur:
            yield cur.key
            cur = cur.next


class Queue(LinkedList):
    # Menambahkan data ke belakang antrean.
    def enqueue(self, data):
        self.append(data)

    # Mengambil dan menghapus data paling depan.
    def dequeue(self):
        if self.head is None:
            return None
        data = self.head.key
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return data

    # Menghapus data dari antrean.
    def remove(self, data):
        prev, cur = None, self.head
        while cur:
            if cur.key == data:
                if prev:
                    prev.next = cur.next
                else:
                    self.head = cur.next
                if cur is self.tail:
                    self.tail = prev
                self.size -= 1
                return True
            prev, cur = cur, cur.next
        return False


class Stack:
    def __init__(self):
        self.top = None

    # Menambahkan data ke atas stack.
    def push(self, data):
        node = Node(data)
        node.next, self.top = self.top, node

    # Mengambil dan menghapus data paling atas.
    def pop(self):
        data = self.top.key
        self.top = self.top.next
        return data

    def is_empty(self):
        return self.top is None
