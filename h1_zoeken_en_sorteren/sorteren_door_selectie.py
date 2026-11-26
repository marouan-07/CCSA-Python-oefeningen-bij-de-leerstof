def selection_sort_vooraan(a):
    n = len(a)

    for i in range(n - 1):
        positie = i

        for j in range(i + 1, n):
            if a[j] < a[positie]:
                positie = j

        a[i], a[positie] = a[positie], a[i]
        print(a)

a = [int(_) for _ in input().split()]
selection_sort_vooraan(a)

# test met '44 55 12 42 94 18 6 67'