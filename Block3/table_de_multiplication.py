num = int(input("entrer a number from 1 to 11: "))
for i in range(1, 11):
    i += 1
    cont = num * i

    print(f"{num} x {i} = {cont}")