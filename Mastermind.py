from random import randrange

while True:
    #difficulty = input("Choose a difficulty level: easy, medium, hard: ")
    difficulty = ("medium")
    if difficulty == "easy":
        masterMind = randrange(99, 1000)
    elif difficulty == "medium":
        masterMind = randrange(999, 10000)
    elif difficulty == "hard":
        masterMind = randrange(9999, 100000)
    else:
        print("Invalid difficulty")
        continue

    print(masterMind)

    codeSpeler = input("Voer een getal in: ")

    splitGetal = list(codeSpeler)
    print(splitGetal)


    if input("opnieuw????? y/n ") == "n":
        break