resultat = float(input("Enter the first number: "))

while True:
    tegn = input("Enter an operator (+, -, *, /, %)  (or type '=' to finish): ")
    if tegn == '=':
        break
    tall = float(input("Enter a number: "))
    if tegn == '+':
        resultat += float(tall)
    elif tegn == '-':
        resultat -= float(tall)
    elif tegn == '*':
        resultat *= float(tall)
    elif tegn == '/':
        resultat /= float(tall)
    elif tegn == '%':
        resultat = (resultat / 100) * tall
    elif tegn == '' or resultat == '' or tall == '':
        print("You did not enter a number or an operator.")
    elif tegn == '*' or tegn == '/' and tall == 0:
        print("You cannot divide by zero.")

print("The result is: ", resultat)