
prix = float(input("Prix au compteur : "))
heure = int(input("Heure (0 à 23) : "))
if prix < 0 or heure < 0 or heure > 23:
    print("Erreur : prix négatif ou heure invalide.")
else:
    est_nuit = (heure >= 20) or (heure < 6)
    if est_nuit:
        a_payer = prix * 1.5
        print(f"À payer : {a_payer:.2f} DH")
    else:
        a_payer = prix
        print(f"À payer : {a_payer:.2f} DH")

        
        
  