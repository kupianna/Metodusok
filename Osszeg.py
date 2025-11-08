import random


def nehanyszamosszege(darab):
    osszeg = 0
    i = 0

    while i < darab:
        szam = random.randint(1,10)
        print(f"{i+1},szam: {szam}")
        osszeg = osszeg + szam
        i = i + 1

    print("néhány szám összege: ", osszeg)

def egytolotig (darab):
    osszeg = 0
    i = 1

    while i <=5:
        osszeg = osszeg + i
        i=i+1
    print("1+2+3+4+5 = ", osszeg)

def atlag(darab):
    osszeg = 0
    i = 0

    while i < darab:
        szam = random.randint(1,10)
        print(f"{i + 1}, szam : {szam}")
        osszeg = osszeg + szam
        i = i + 1
        atlag = osszeg / darab
        i=i+1
    print(f"{darab} szám összegének átlaga: {atlag}")

def ketszamatlaga(also, felso):
   szam1 = random.randint (szam1,szam2)
   szam2 = random.randint (szam1,szam2)
   print(f"{darab} A két véletlen szám összege: {osszeg}")

def nehanyparosszam():
    parosdb = 0
    i = 0

    while i < szamdarab:
    szam = random.randint(1, 10)
        print(f"{i + 1},szam: {szam}")
        if szam % 2 == 0:
            parosdb = parosdb + 1

        i = i + 1
    print("párosak száma: ", parosdb)

