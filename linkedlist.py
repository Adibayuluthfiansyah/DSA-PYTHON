class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def __repr__(self):
        if self.head is None:
            return "[]"

        nodes = []
        last = self.head
        while last is not None:
            nodes.append(str(last.value))
            last = last.next
        return "[ " + " -> ".join(nodes) + " ]"

    def __contains__(self, value):
        last = self.head
        while last is not None:
            if last.value == value:
                return True
            last = last.next
        return False

    def __len__(self):
        last = self.head
        counter = 0
        while last is not False:
            counter += 1
            last = last.next
        return counter

    def append(self, value):
        if self.head is None:
            self.head = Node(value)
        else:
            last = self.head
            while last.next:
                last = last.next
            last.next = Node(value)

    def prepend(self, value):
        first_node = Node(value)
        first_node.next = self.head
        self.head = first_node

    def insert(self, value, index):
        if index == 0:
            self.prepend(value)
        else:
            if self.head is None:
                raise ValueError("Index head empty")
            else:
                last = self.head

                for i in range(index - 1):
                    if last.next is None:
                        raise IndexError("Index head empty")
                    last = last.next
                new_node = Node(value)
                new_node.next = last.next
                last.next = new_node

    def delete(self, value):
        last = self.head
        if last is None:
            return
        if last.value == value:
            self.head = last.next
            return
        while last.next is not None:
            if last.next.value == value:
                last.next = last.next.next
                return
            last = last.next

    def pop(self, index):
        if self.head is None:
            raise IndexError("Index head empty")

        if index == 0:
            popped_value = self.head.value
            self.head = self.head.next
            return popped_value
        last = self.head
        for i in range(index - 1):
            if last.next is None or last.next.next is None:
                raise IndexError("Index head empty")
            last = last.next
            popped_value = last.next.value
            last.next = last.next.next
            return popped_value

    def get(self, index):
        if self.head is None:
            raise ValueError("Index head empty")
        else:
            last = self.head
            for i in range(index):
                if last.next is None:
                    raise ValueError("Index head empty")
                last = last.next
            return last.value


if __name__ == "__main__":
    ll = LinkedList()
    ll.append(10)
    ll.append(50)
    ll.append(45)
    ll.append(88)
    ll.append(66)

    ll.prepend(100)

    ll.insert(78, 2)

    ll.delete(88)

    print(ll)
