tall_en = float(input("Skriv inn en tall: "))
tall_to = float(input("Skriv inn andre tall: "))

tegn = input("Hva vil du gjore med dem? skriv +, -, *, / eller **: ")

if tegn == "+":
    print(tall_en, tegn, tall_to, "=", tall_en + tall_to)
elif tegn == "-":
    print(tall_en, tegn, tall_to, "=", tall_en - tall_to)
elif tegn == "*":
    print(tall_en, tegn, tall_to, "=", tall_en * tall_to)
elif tegn == "/":
    print(tall_en, tegn, tall_to, "=", tall_en / tall_to)
elif tegn == "**":
    print(tall_en, tegn, tall_to, "=", tall_en ** tall_to)
else:
    print("du skrev ikke nummer eller ikke riktig tegn")
