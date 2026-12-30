
secret = 37
essais = 0
while True:
    num = int(input("Guess a number: "))
    essais += 1
    if num > secret:
        print("Trop grand")
    elif num < secret :
        print("Trop petit")
    else:
        num == secret

        print(f"Bravo, trouvé en {essais} essais")
        break    


