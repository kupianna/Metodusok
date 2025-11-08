import random
#nem látják a különböző metódusok a változókat - ne használd!

def szamgeneralas():
    szam= random.randint(0,9)
    print("titkos szám generálása")
    i=0
    while i<3:
            jatekosoktippelnek()
            ellenorzes()
    i+= i


def jatekosokletrehozasa():
    print("Jatékosok létrehozása")
    jatekos1= -1
    jatekos2= -1
    jatekos3= -1

def jatekosoktippelnek():
    print("Játékosok tippelnek")
    jatekos1 = random.randint(0,9)
    jatekos2 = random.randint(0,9)
    jatekos3 = random.randint(0,9)

def ellenorzes():
    print("Ellenőrzés")


def megjelenites():
    print("Megjelenítés")


def nyertes():
    print("Nyertes")
