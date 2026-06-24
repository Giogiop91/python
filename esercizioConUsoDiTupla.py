#Funzione per trovare il più alto della classe
#Usate una struttura dati per la gestione di dati associati, come nomi e altezze degli studenti
#create una funzione che trova lo studente più alto

studenti = [ ("Luigi", 190),
             ("Luisa", 160),
             ("Giovani", 185),
             ("Maria Rosa", 173),
             ("Lucia", 180),
             ("Marco Antonio", 180),
             ("Giluio Cesare", 185),
             ("Er pupone", 177)
           ]

def trovaPiuAlto(studenti):
    nomeMax = studenti[0][0]
    altezzaMax = studenti[0][1]
    
    for nome, altezza in studenti:
        
        if altezza > altezzaMax :
            nomeMax = nome
            altezzaMAx = altezza
            
    return nomeMax, altezzaMax
    
nome, altezza = trovaPiuAlto(studenti)

print("Lo studente più alto è :", nome, ", ed è alto : ", altezza)


