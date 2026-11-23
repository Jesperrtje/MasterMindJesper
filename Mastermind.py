from random import randrange

# difficulty = input("Kies moeilijkheids level: easy, medium, hard: ")
difficulty = ("medium")
if difficulty == "easy":
    geheimCode = randrange(100, 1000)
elif difficulty == "medium":
    geheimCode = randrange(1000, 10000)
elif difficulty == "hard":
    geheimCode = randrange(10000, 100000)
else:
    print("Invalid difficulty")

keer = 0
while True:

    print(geheimCode)
    geheimCodeStr = str(geheimCode)
    codeSpeler = input("Voer een getal in: ")
    keer += 1


    if codeSpeler == (geheimCodeStr):
        print("nummer geraden na",keer, "keer")
        if keer == 1:
            print("cheater...")
        break
    else:
        codelist = list(codeSpeler)
        # print(codelist)
        length = len(codelist)
        if length == 4:
            if codelist[0] == geheimCodeStr[0]:
                eerste = geheimCodeStr[0]
            else:
                eerste = "x"
            if codelist[1] == geheimCodeStr[1]:
                tweede = geheimCodeStr[1]
            else:
                tweede = "x"
            if codelist[2] == geheimCodeStr[2]:
                derde = geheimCodeStr[2]
            else:
                derde = "x"
            if codelist[3] == geheimCodeStr[3]:
                vierde = geheimCodeStr[3]
            else:
                vierde = "x"

            print(eerste, tweede, derde, vierde)




