class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
    def append(self, value):
        # Өзіңіз іске асырыңыз
        self.append(value)
        self.append("X")
        pass

    def insert_after(self, target, value):
        # target табылса True, әйтпесе False қайтарыңыз
        for i in self:
            if i=="Z":
                return "True"
            return "False"
        pass

    
linked = SinglyLinkedList()
for value in ["A", "B", "C"]:
    linked.append(value)
print(linked.insert_after("B", "X"))
print(linked.insert_after("Z", "Y"))
