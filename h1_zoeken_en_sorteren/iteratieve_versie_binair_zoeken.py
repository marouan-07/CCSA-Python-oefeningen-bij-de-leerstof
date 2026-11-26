def zoek_binair(zoekItem, rij):
    n = len(rij)
    l = 0
    r = n - 1
    
    # Herhalen totdat slechts één element overblijft (l == r)
    while l != r:
        print(f"{l}, {r}")

        m = (l + r) // 2

        if rij[m] < zoekItem: # het gezochte getal moet rechts liggen, dus  
            l = m + 1         # schuift `l` voorbij `m`
        else:                 # Anders zoeken we links verder of houden we `m`  
            r = m             # als mogelijke eerste match.

    if rij[l] == zoekItem:  # Gevonden? Dan geeft de functie de index terug. 
        return l            # Anders geeft ze `-1` terug, wat betekent: niet
    return -1               # gevonden.

# testen
if __name__ == "__main__":
    index = zoek_binair(70, [0, 10, 20, 30, 40, 50, 60, 70, 80, 90])
    print(f"index = {index}")