from random import randrange
keer = 0
# Moeilijksheidgraad
difficulty = input("Kies moeilijkheids level: easy, medium, hard: ")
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
    geheimCode = randrange(100, 1000)
    print("geen goeie diffculty")
    length = 4


while True:

    geheimCodeStr = str(geheimCode)
    codeSpeler = input(f"Voer een getal in van {length} cijfers: ")
    keer += 1


    if codeSpeler == (geheimCodeStr):
        print(f"nummer geraden na {keer} keer")
        break
    else:
        for i in range(length):
            if codeSpeler[i] == geheimCodeStr[i]:
                print(codeSpeler[i], "✅")
            elif codeSpeler[i] in geheimCodeStr:
                print(codeSpeler[i], "🟡")
            else:
                print(codeSpeler[i], "❌")





