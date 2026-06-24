totCaramelle=int(input("Inserisci Caramelle : "))
totPersone=int(input("Inserisci Persone :"))

caramelleAPersona= totCaramelle // totPersone;
caramelleRimaste= totCaramelle % totPersone;

print("Caramelle a persona :", caramelleAPersona)
print("Caramelle rimaste :", caramelleRimaste)