from Stadion import Stadion
from datetime import datetime

stadionoklista=[]

def beolvasas():
    file= open("stadionok.txt", "r", encoding="UTF-8")
    file.readline()
    stadionok = file.readlines()
    file.close()
    i=0
    while i<len(stadionok):
        sor=stadionok[i].strip().split(";")
        stadion=Stadion(sor[0],sor[1],int(sor[2]),sor[3],sor[4])
        stadionoklista.append(stadion)
        i+=1

def newyork():
    ny=0
    i=0
    while i<len(stadionoklista):
        if stadionoklista[i].varos == "New York":
            ny+=1
        i+=1
    print(f"New Yorkban {ny}-db stadion van")

def csapatszam():
    i=0
    csapatok=0
    while i<len(stadionoklista):
        csapatok+=stadionoklista[i].csapatokSzama
        i+=1
    print(f"Az összes csapatszám: {csapatok}")

def elott():
    i=0
    csapatok=[]
    while i<len(stadionoklista):
        datumstr = stadionoklista[i].elso
        datum = datetime.strptime(datumstr, "%Y-%m-%d")
        if datum < datetime.strptime("1900-01-01", "%Y-%m-%d"):
            csapatok.append(stadionoklista[i].nev)
        i+=1
    print("Stadionok ahol 1900 előtt játszottak:")
    i=0
    while i<len(csapatok):
        print(csapatok[i])
        i+=1

def ota():
    i=0
    ota=0
    datumstr = stadionoklista[i].utolso
    datum = datetime.strptime(datumstr, "%Y-%m-%d")
    while i<len(stadionoklista):
        if datum < datetime.strptime("2000-01-01", "%Y-%m-%d"):
            ota+=1
        i+=1
    print(f"Stadionok ahol 2000 óta nem volt mérkőzés: {ota}")

def buffalo():
    i=0
    buffalo=0
    while i<len(stadionoklista):
        if stadionoklista[i].varos == "Buffalo":
            buffalo+=stadionoklista[i].csapatokSzama
        i+=1
    print(f"Összesen {buffalo} csapat játszott Buffaloban")
