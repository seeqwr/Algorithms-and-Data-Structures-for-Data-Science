from collections import deque

queue = deque()
print(list(queue))

queue.append("A")
print(list(queue))

queue.append("B")
print(list(queue))

queue.append("C")
print(list(queue))

served = queue.popleft()
print("Кезектен шықты:", served)
print("Қалған кезек:", list(queue))
print("FRONT:", queue[0])
print("REAR:", queue[-1])