from collections import deque

requests = deque(["B", "C"])
print(list(requests))

requests.append("D")
print(list(requests))

requests.appendleft("URGENT")
print(list(requests))

first = requests.popleft()
print("Басынан шықты:", first)
print(list(requests))

last = requests.pop()
print("Соңынан шықты:", last)
print(list(requests))