def evalueer_postfix(expressie):
    stapel = []
    for token in expressie:
        if token in ["+", "-", "*", "/"]:
            rechter = stapel.pop()
            linker = stapel.pop()
        # eerst rechter want bij 3 - 5 is 5 rechts van de -, dus die komt als laatste van de stapel.

            if token == "+":
                resultaat = linker + rechter
            elif token == "-":
                resultaat = linker - rechter
            elif token == "*":
                resultaat = linker * rechter
            else:
                resultaat = linker / rechter

            stapel.append(resultaat)
            # als token een operator is, zet resultaat achteraan de lijst terug
        else:
            stapel.append(float(token))
            # als token een getal is ipv een operator

    return stapel.pop()
    # haalt laatste getal van de stapel en geeft terug als antwoord
        
def infix_naar_postfix(expressie):
    postfix = []
    operatoren = []
    prioriteit = {"+": 1, "-": 1, "*": 2, "/": 2}

    for token in expressie:
        if token not in ["+", "-", "*", "/", "(", ")"]:
            postfix.append(token)
        # als token geen operator/haakje is, zet getal meteen in uitvoerlijst
        elif token == "(":
            operatoren.append(token)
        elif token == ")":
            while operatoren and operatoren[-1] != "(":
                postfix.append(operatoren.pop())
            operatoren.pop()
        else:
            while (operatoren
                   and operatoren[-1] != "("
                   and prioriteit[operatoren[-1]] >= prioriteit[token]):
                postfix.append(operatoren.pop())
    
            operatoren.append(token)
            
    while operatoren:
        postfix.append(operatoren.pop())

    return postfix

def rekenmachine(s):
    infix_tokens = s.split()
    postfix_tokens = infix_naar_postfix(infix_tokens)
    return evalueer_postfix(postfix_tokens)
