#Python kalkulator :DDD

#Vi begynner fra å skrive resultat, fordi det blir lettere for meg å kode alt. Så liksom jeg har et "lomme" med første tall, også alle neste operasjonene skjer gjennom resultatet, så jeg deler tall på resultat osv.
print("################################")
print("# En veldig kult kalkulator :D #")
print("################################")

resultat = float(input("---> Enter the first number: "))

def regne(resultat, history):
    while True:
        tegn = input("---> Enter an operator (+, -, *, /, **, %)  (or type '=' to finish): ")
        if tegn == '=':
            break
        tall = float(input("---> Enter a number: "))
        history.append((resultat, tegn, tall))
        if tegn == '+':
            resultat += float(tall)
        elif tegn == '-':
            resultat -= float(tall)
        elif tegn == '*':
            resultat *= float(tall)
        elif tegn == '/':
            resultat /= float(tall)
        elif tegn == '**':
            resultat **= float(tall)
        elif tegn == '%':
            resultat = (resultat / 100) * tall
        else:
            print("You did not enter a number or an operator.")
        
        #thank you deleted user fra reddit
        print(*history, sep=" ")
        
        
    
    return resultat, history


history = []


#laget av KI, som jeg forstått - vi skriver resultat og history først, de gir info til funksjon, funksjon gjor sin jobb, også dette linje skriver inn hva vi fått fra funskjon
resultat, history = regne(resultat, history)

# KI sa om \n ting, liksom når jeg googled om "Hvordan legger man til mellomrom mellom linjer i Python-terminalen?", svaret var \n
print("\n")
print("Resultaten er: ", resultat)
print("-------------------------------")
print("Vil du begynne på nytt eller fortestte?", "\n")
# spor_fortsett = input("Skriv 'ny' for nytt regnestykke eller 'fortsett' for å fortsette fra din resultatet: ")

while True:
    spor_fortsett = input("---> Skriv 'ny' for nytt regnestykke eller 'fortsett' for å fortsette fra din resultatet, eller 'end' for å bli ferdig: ")

    if spor_fortsett == 'ny':
        print("Da begynner vi på nytt!")
        resultat = resultat - resultat
        history.clear()
        resultat = float(input("---> Enter the first number: "))
        resultat, history = regne(resultat, history)
        print("\n")
        print("Resultaten er: ", resultat)
        print("-------------------------------")
        print("Vil du begynne på nytt eller fortestte?", "\n")
    elif spor_fortsett == 'fortsett':
        history.clear()
        print("Da fortsetter vi fra resultatet!")
        print("Resultaten var: ", resultat)
        resultat, history = regne(resultat, history)
        print("\n")
        print("Resultaten er: ", resultat)
        print("-------------------------------")
        print("Vil du begynne på nytt eller fortestte?", "\n")
    elif spor_fortsett == 'end':
        break