import math

article = input("enter your article: ")
price =  float(input("enter price: "))
quantity = int(input("enter quantity: "))
discount_rate = float(input("Resume of % : "))

total = price * quantity
discount = total * discount_rate / 100
final_price = total - discount

print("=========== INVOICE =============")
print(f"{article} x {price}")
print("---------------------")
print(f"Total : {total:.2f} DH")
print("---------------------")
print(f"Remise : {discount:.2f} DH")
print("---------------------")
print(f"A payer : {final_price:.2f} DH")
print("================================")

