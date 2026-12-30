n = int(input("Nombre de départ : "))

etapes = 0
maximum = n

while n != 1:
    if n % 2 == 0:
        n //= 2
    else:
        n = n * 3 + 1

    etapes += 1
    if n > maximum:
        maximum = n

print(f"Nombre d'étapes : {etapes}")
print(f"Plus grand nombre : {maximum}")