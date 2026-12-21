"""Câu 2 & Câu 6: Hàng đợi hỗ trợ kỹ thuật cài bằng danh sách liên kết đơn."""


class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def peek(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        kq = []
        cur = self.head
        while cur is not None:
            kq.append(cur.value)
            cur = cur.next
        return kq

    def enqueue(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def dequeue(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value

    def size(self):
        return self._size

    def huy_yeu_cau(self, ma):
        if self.head is None:
            return False
        if self.head.value == ma:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            self._size -= 1
            return True
        prev = self.head
        cur = self.head.next
        while cur is not None:
            if cur.value == ma:
                prev.next = cur.next
                if cur is self.tail:
                    self.tail = prev
                self._size -= 1
                return True
            prev = cur
            cur = cur.next
        return False