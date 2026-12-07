from random import randrange
import time

#kleuren voor kleuren
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
BRIGHT_BLUE = "\033[94m"
BRIGHT_YELLOW = "\033[93m"
RESET = "\033[0m"

#timer voor ja
startTime = time.time()

while True:
    keer = 0

    #kiest de moeilijkheidsgraad
    difficulty = input(f"Kies moeilijkheids level:{GREEN}easy, {YELLOW}medium, {RED}hard: {RESET}")
    if difficulty == "easy":
        geheimCode = randrange(100, 1000)
        length = 3
    elif difficulty == "medium":
        geheimCode = randrange(1000, 10000)
        length = 4
    elif difficulty == "hard":
        geheimCode = randrange(10000, 100000)
        length = 5
    else:
        geheimCode = randrange(1000, 10000)
        print(f"geen goeie difficulty, {YELLOW}medium{RESET} gekozen")
        length = 4
        print(geheimCode)

    geheimCodeStr = str(geheimCode)

    #de geheime code raden
    while True:
        keer += 1

        while True:
            codeSpeler = input(f"Voer een getal in van {BRIGHT_BLUE}{length}{RESET} cijfers: ")
            if codeSpeler.isdigit() and len(codeSpeler) == length:
                break
            print("niet geldig!!")

        if codeSpeler == geheimCodeStr:
            print(f"nummer geraden na {BRIGHT_YELLOW}{keer}{RESET} keer")
            break
        #input van gebruiker checken
        else:
            for i in range(length):
                if codeSpeler[i] == geheimCodeStr[i]:
                    print(codeSpeler[i], "✅")
                elif codeSpeler[i] in geheimCodeStr:
                    print(codeSpeler[i], "🟡")
                else:
                    print(codeSpeler[i], "❌")

    #opnieuw ja of nee
    while True:
        endTime = time.time()
        Time = endTime - startTime
        print(f"Het duurde {Time} seconde om te winnen!")
        opnieuw = input(f"Wilt u opnieuw? {GREEN}y{RESET}/{RED}n{RESET}: ").lower()
        if opnieuw in ("y", "n"):
            break
        print("niet geldig!!")

    if opnieuw == "n":
        print(f"{GREEN}Bedankt{RESET} voor het spelen")
        break