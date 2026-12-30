hauteu = int(input("Hauteu: "))
for i in range(1, hauteu + 1):
    espaces = " " * (hauteu - i)
    etoiles = "*" * (2 * i - 1)
    print(espaces + etoiles)