#In una certa scuola le visite d’istruzione sono organizzate secondo il seguente schema:
# Classi prime: tutte le prime visiteranno Il museo egizio di Torino
# Classi seconde: la 2^A visiterà il Duomo di Milano, tutte le altre seconde visiteranno il Castello Sforzesco di Milano
# Classi terze: tutte le terze visiteranno le Gallerie degli Uffizi di Firenze
# Classi quarte: la 4^B visiterà il Colosseo a Roma,
#                  la 4^C il Pantheon a Roma,
#                  tutte le altre quarte i Musei Vaticani.
# Classi quinte: tutte le quinte visiteranno il Cern di Ginevra.
#Scrivere un programma che richieda la classe (un numero intero tra 1 e 5),
#la sezione (una lettera maiuscola) e indichi la meta prevista sulla base dello schema precedente.
classeuno= 0
sezioneuno = 0
classe = 0
sezione =""
while(classe < 1 or classe > 5):
    if(classeuno == 0):
        classe = int(input("Digitare 1 per le classi del primo anno fino a 5 per la classe del quinto anno : "))
        classeuno = classeuno + 1
    else:
        classe = int(input("Perfavore digitare un numero da 1 a 5 : \n Digitare 1 per le classi del primo anno fi a 5 per la classe del quinto anno : "))
while sezione not in ["A", "B", "C"]:
    if(sezioneuno == 0):
        sezione = input("Digitare la sezione con lettera maioscola esempio A , B , C : ")
        sezioneuno = sezioneuno + 1
    else:
        sezione = input("Perfavore digitare una lettera maioscola : \n Digitare la sezione con lettera maioscola esempio A , B , C  : ")

if(classe == 5):
    print("Gli studenti della : ", str(classe) + sezione + " visiteranno il Cern di Ginevra")
elif (classe == 4):
    if(sezione == "A"):
        print("Gli studenti della : ", str(classe) + sezione + " visiteranno i Musei Vaticani")
    elif(sezione == "B"):
        print("Gli studenti della : ", str(classe) + sezione + " visiteranno il Colosseo a Roma")
    else:
        print("Gli studenti della : ", str(classe) + sezione + " visiteranno il Pantheon a Roma")
elif (classe == 3):
   print("Gli studenti della : ", str(classe) + " e delle sezioni A, B, C visiteranno le Gallerie degli Uffizi di Firenze")
elif (classe == 2):
    if(sezione == "A"):
        print("Gli studenti della : ", str(classe) + sezione + " il Duomo di Milano")
    else:
        print("Gli studenti della : ", str(classe) + " sezione B, C visiteranno il Castello Sforzesco di Milano")
else:
    print("Gli studenti della : ", str(classe) + sezione + " visiteranno Il museo egizio di Torino")

