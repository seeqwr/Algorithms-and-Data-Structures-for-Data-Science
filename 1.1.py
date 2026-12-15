def count_positive(a):
    count = 0
    for i in a:
        if i>0:
            count += 1
    return count

a = [-3,5,0,7,-2,4]
print(count_positive(a))