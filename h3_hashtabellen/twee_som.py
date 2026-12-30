def two_sum(getallen, doel):
    n = len(getallen)

    for i in range(n):
        for j in range(i + 1, n):
            if getallen[i] + getallen[j] == doel:
                return (i, j)
    return None

def two_sum_hash(getallen, doel):
    # lege hashtabel
    gezien = {}

    for i, waarde in enumerate(getallen):
        nodig = doel - waarde
        if nodig in gezien:
            return (gezien[nodig], i)
        gezien[waarde] = i

    return None


