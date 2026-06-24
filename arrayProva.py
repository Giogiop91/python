#Realizzare una funzione per spostare verso sinistra gli elementi di un array
# e poi un'altra per invertirli

lista = [ 8, 48, 59, 57, 21, 24, 27, 23, 1, 24, 6, 7, 6, 7]

def sposta(lista):
    elemento = lista[0]
    lunghezza = len(lista)
    for i in range(lunghezza - 1):
       lista[i] = lista [i +1]
    lista[-1] = elemento
    return lista

def inverti(lista):
    
    return lista.reverse()

listaSpostata = sposta(lista)

listaInversa = inverti(listaSpostata)

print("La lista", lista)

print("La Lista Spostata", listaSpostata)

print("La lista invertita", listaInversa)
    