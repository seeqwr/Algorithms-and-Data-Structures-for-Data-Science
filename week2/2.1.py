class Stack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)
        pass

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items.pop()
        pass

    def peek(self):
        return self._items[-1]
        pass

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


def balanced_parentheses(text):
    stack = Stack()
    for char in text:
        if char == "(":
            stack.push(char)
        elif char == ")":
            if stack.is_empty():
                return False
            stack.pop()
        pass
    return stack.is_empty()


if __name__ == "__main__":
    stack = Stack()
    stack.push("A")
    stack.push("B")
    print(stack.peek())
    print(stack.pop())
    stack.push("C")
    print(stack.size(), stack.peek())

    for text in ["(a + b)", "((a + b)", "a + b)", "(()())", ")("]:
        print(text, balanced_parentheses(text))

    try:
        Stack().pop()
    except IndexError:
        print("Empty stack: IndexError")