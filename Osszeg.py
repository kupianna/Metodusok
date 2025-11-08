import random


def nehanyszamosszege():
    osszeg = 0
    i = 0
    while i < 3:
        szam = random.randint(1,10)
        print(f"{i+1},szam: {szam}")
        osszeg = osszeg + random.randint(1,10);
        i = i + 1

    print("néhány szám összege: ", osszeg)
    nehanyszamosszege()
