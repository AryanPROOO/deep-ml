def distance(a, b):
    total =0
    for i in range(len(a)):
        total += (a[i]-b[i]) ** 2
    return total ** 0.5