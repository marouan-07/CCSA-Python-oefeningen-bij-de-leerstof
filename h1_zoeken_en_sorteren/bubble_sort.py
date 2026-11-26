def bubble_sort(a):
    n = len(a)  # hoeveel getallen zitten in de lijst?
    aantal = 0  # bijhouden hoe vaak het if-statement wordt uitgevoerd

    for i in range(n - 1):
        for j in range(n - 1, i, -1):
            aantal += 1
            if a[j - 1] > a[j]:
                a[j - 1], a[j] = a[j], a[j - 1]
        print(a)
    print(f"Voor een rij van lengte {n} werd het if-statement {aantal} keer uitgevoerd")

a = [int(_) for _ in input().split()] # lees 1 2 3 4 als de lijst [1, 2, 3, 4]
bubble_sort(a) # geeft lijst aan de functie