class Block:
    def __init__(self, value):
        self.value = value
        self.next = None


class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    def __len__(self):
        return self.size

    def __repr__(self):
        items = []
        current_item = self.top
        while current_item is not None:
            items.append(str(current_item.value))
            current_item = current_item.next
        return ", ".join(items)

    def push(self, value):
        new_block = Block(value)
        new_block.next = self.top
        self.top = new_block

        self.size += 1

    def pop(self):
        if self.top is None:
            raise ValueError("Stack is empty")
        pop_value = self.top.value
        self.top = self.top.next
        self.size -= 1
        return pop_value

    def peek(self):
        if self.top is None:
            raise ValueError("Stack is empty")
        return self.top.value

    def is_empty(self):
        return self.top is None


if __name__ == "__main__":
    stack = Stack()

    stack.push(10)
    stack.push(90)
    stack.push(45)
    stack.push(89)
    stack.push(67)
    stack.push(54)

    print(stack)
    print(stack.peek())

    print(stack.pop())
    print(stack)
    print(stack.pop())
    print(stack)
    print(stack.pop())
    print(stack)
    print(stack.pop())
    print(stack)
