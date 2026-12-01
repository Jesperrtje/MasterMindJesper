import random
import time


# Geheime code maken
def maak_code(aantal):
    code = ""

    for i in range(aantal):
        code += str(random.randint(0, 9))

    return code


print("🎮 Welkom bij Mastermind!")

# Opnieuw spelen
opnieuw = "ja"

while opnieuw == "ja":

    # Moeilijkheid kiezen
    print("Kies een moeilijkheidsgraad:")
    print("1. 🟢 Makkelijk (3 cijfers)")
    print("2. 🟡 Gemiddeld (4 cijfers)")
    print("3. 🔴 Moeilijk (5 cijfers)")

    keuze = input("Maak je keuze: ")

    if keuze == "1":
        aantal = 3
        print("🟢 Je hebt makkelijk gekozen!")

    elif keuze == "2":
        aantal = 4
        print("🟡 Je hebt gemiddeld gekozen!")

    elif keuze == "3":
        aantal = 5
        print("🔴 Je hebt moeilijk gekozen!")

    else:
        aantal = 4
        print("Ongeldige keuze, we gebruiken gemiddeld.")

    code = maak_code(aantal)
    pogingen = 0

    print("🔐 Raad de code van", aantal, "cijfers.")

    # Timer starten
    start_tijd = time.time()

    # Blijven raden totdat de code goed is
    while True:
        gok = input("🔢 Raad de code: ")

        # Controleren van de invoer
        if len(gok) != aantal or not gok.isdigit():
            print("Voer precies", aantal, "cijfers in!")
            continue

        pogingen += 1

        # Controleren of de code goed is
        if gok == code:
            eind_tijd = time.time()
            speeltijd = eind_tijd - start_tijd

            print("🎉 Gefeliciteerd! Je hebt gewonnen!")
            break

        else:
            print("❌ Helaas, probeer opnieuw!")

            # Feedback geven
            for i in range(aantal):
                if gok[i] == code[i]:
                    print(gok[i], "✅")
                elif gok[i] in code:
                    print(gok[i], "🟡")
                else:
                    print(gok[i], "❌")

    # Aantal pogingen en speeltijd laten zien
    print("🏆 Je had", pogingen, "pogingen nodig.")
    print("⏱️ Je speeltijd was", round(speeltijd, 2), "seconden.")

    opnieuw = input("🔄 Wil je opnieuw spelen? (ja/nee): ").lower()

    while opnieuw != "ja" and opnieuw != "nee":
        print("Schrijf alleen ja of nee!")
        opnieuw = input("🔄 Wil je opnieuw spelen? (ja/nee): ").lower()

print("👋 Bedankt voor het spelen!")