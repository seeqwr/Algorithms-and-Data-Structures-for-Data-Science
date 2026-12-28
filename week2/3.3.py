from collections import deque
from timeit import repeat

def list_queue(n):
    q = list(range(n))
    while q:
        q.pop(0)

def deque_queue(n):
    q = deque(range(n))
    while q:
        q.popleft()

def measure(func, n):
    return min(repeat(lambda: func(n), repeat=3, number=1))

for n in [1000, 2000, 4000]:
    print(n, measure(list_queue, n), measure(deque_queue, n))

requests = deque(["B", "C"])
requests.append("D")           # қарапайым сұраныс
requests.appendleft("URGENT")  # басымдықты (шұғыл) сұраныс
first = requests.popleft()
last = requests.pop()

queue = deque()
queue.append("A")
queue.append("B")
queue.append("C")
served = queue.popleft()