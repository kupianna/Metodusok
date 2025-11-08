from Kitalalosmetodussal import szamgeneralas, jatekosokletrehozasa, nyertes, jatekosoktippelnek, ellenorzes, \
    megjelenites

from Osszeg import nehanyszamosszege



def jatek():
    szamgeneralas()
    jatekosokletrehozasa()
    i = 0
    while i < 3:
        jatekegykore()
        i= i + 1
    nyertes()


def jatekegykore():
    jatekosoktippelnek()
    ellenorzes()
    megjelenites()