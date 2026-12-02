#Python kalkulator :DDD

#Vi begynner fra å skrive resultat, fordi det blir lettere for meg å kode alt. Så liksom jeg har et "lomme" med første tall, også alle neste operasjonene skjer gjennom resultatet, så jeg deler tall på resultat osv.

while True:

    resultat = float(input("Enter the first number: "))

    #viser hva brukeren skrev, fordi brukeren er dom
    print(resultat)

    #Loop hvilket stopper bare når du skriver "=". Så skriver vi tegn (tegn vi skal dele, plusse, osv resultatet på), også hvilket tall skal vi gjore det med. 
    while True:
        tegn = input("Enter an operator (+, -, *, /, **, %)  (or type '=' to finish): ")
        if tegn == '=':
            break
        tall = float(input("Enter a number: "))
        history = []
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
        
        print(history)

    # KI sa om \n ting, liksom når jeg googled om "Hvordan legger man til mellomrom mellom linjer i Python-terminalen?", svaret var \n
    
    print("\n")
    print("Resultaten er: ", resultat)
    print("-------------------------------")
    print("Vil du begynne på nytt eller fortestte? (Skriv 'ny' for nytt regnestykke eller 'fortsett' for å fortsette fra din resultatet)", "\n")
    spor_fortsett = input("Skriv 'ny' for nytt regnestykke eller 'fortsett' for å fortsette fra din resultatet: ")

    if spor_fortsett == 'ny':
        print("Da begynner vi på nytt!")
        continue
   
    elif spor_fortsett == 'fortsett':
        print("Da fortsetter vi fra resultatet!")
        
        