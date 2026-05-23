for i in range(1, 100):
    k = 1
    while k*k <= i:
        if k*k == i:
            print(i)
            break
        k += 1
