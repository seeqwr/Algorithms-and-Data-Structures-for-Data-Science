class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
    def append(self, value):
        node = Node(value)

        if self.head is None:
            self.head = node
        else:
            self.tail.next = node

        self.tail = node
        pass

    def insert_after(self, target, value):
        current = self.head

        # Идём по цепочке, пока не найдём target
        while current is not None and current.data != target:
            current = current.next

        if current is None:
            return False

        # Вставляем новый узел между найденным и следующим
        node = Node(value)
        node.next = current.next
        current.next = node

        if current is self.tail:
            self.tail = node

        return True
        pass

    def to_list(self):
        result = []
        current = self.head

        while current is not None:
            result.append(current.data)
            current = current.next

        return result
        pass

linked = SinglyLinkedList()
for value in ["A", "B", "C"]:
    linked.append(value)
print(linked.insert_after("B", "X"))
print(linked.to_list())
print(linked.insert_after("Z", "Y"))

test = SinglyLinkedList()
test.append("A")
print(test.head is test.tail and test.head.data == "A")