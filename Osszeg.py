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


