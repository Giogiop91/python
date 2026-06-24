print("Stampiamo l'allocazione di memoria")
x = 5;
y = x;
print("allocazione di x :")
print(id(x))
print("allocazione di y :")
print(id(x))

x = 12;
print("stampa valore di x:")
print(x)
print("stampa valore di y:")
print(y)
print("allocazione di x,y :")
print(id(x), id(y))
