print("=== Taschenrechner | Dina Azouaghe ===")

def addieren(a, b):
    return a + b

def subtrahieren(a, b):
    return a - b

def multiplizieren(a, b):
    return a * b

def dividieren(a, b):
    if b == 0:
        return "Fehler: Durch 0 kann man nicht teilen!"
    return a / b

while True:
    print("\n--- Menü ---")
    print("1. + Addieren")
    print("2. - Subtrahieren")
    print("3. * Multiplizieren")
    print("4. / Dividieren")
    print("5. Beenden")

    wahl = input("Was möchtest du tun? (1-5): ")

    if wahl == "5":
        print("Bis bald, Dina!")
        break

    if wahl not in ["1", "2", "3", "4"]:
        print("Bitte wähle 1 bis 5!")
        continue

    zahl1 = float(input("Erste Zahl: "))
    zahl2 = float(input("Zweite Zahl: "))

    if wahl == "1":
        ergebnis = addieren(zahl1, zahl2)
        print(f"Ergebnis: {zahl1} + {zahl2} = {ergebnis}")
    elif wahl == "2":
        ergebnis = subtrahieren(zahl1, zahl2)
        print(f"Ergebnis: {zahl1} - {zahl2} = {ergebnis}")
    elif wahl == "3":
        ergebnis = multiplizieren(zahl1, zahl2)
        print(f"Ergebnis: {zahl1} * {zahl2} = {ergebnis}")
    elif wahl == "4":
        ergebnis = dividieren(zahl1, zahl2)
        print(f"Ergebnis: {zahl1} / {zahl2} = {ergebnis}")