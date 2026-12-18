import tracemalloc

def measure_memory(func, a):
    tracemalloc.start()
    try:
        func(a)
        current, peak = tracemalloc.get_traced_memory()
        return peak
    finally:
        tracemalloc.stop()

def baseline(a):
    deviations = []
    for x in a:
        deviations.append(abs(x - 10))
    return sum(deviations)

def improved(a):
    s=0
    for x in a:
        s += abs(x-10)
    return s
    pass


for n in [1000, 10000]:
    a = list(range(n))
    print("n =", n)
    print("Baseline:", measure_memory(baseline, a))
    print("Improved:", measure_memory(improved, a))