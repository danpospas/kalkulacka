print("Zadej 1 pro normalni operaci")
druh = float(input())
if druh == 1:
    print("Zadej číslo")
    cislo = float(input())
    print("Zadej druhe cislo")
    cislo2 = float(input())
    print("Zadej operaci(1 pro sčítání, 2 pro odčítání, 3 pro násobení, 4 pro dělení, 5 pro sin")
    operace = float(input())
    if operace == 1:
        vystup = cislo + cislo2
    else:
        if operace == 2:
            vystup = cislo - cislo2
        else:
            if operace == 3:
                vystup = cislo * cislo2
            else:
                if operace == 4:
                    vystup = cislo / cislo2
else:
    print("Zadej úhel")
    cislo = float(input())
    print("Zadej operaci(5 pro sinus,6 pro cosinus,7 pro tangens,8 pro cotangens")
    operace = float(input())
    if operace == 5:
        uhelRad = cislo * math.pi / 180
        vystup = sin(uhelRad)
    else:
        if operace == 6:
            uhelRad = cislo * math.pi / 180
            vystup = cos(uhelRad)
        else:
            if operace == 7:
                uhelRad = cislo * math.pi / 180
                vystup = tan(uhelRad)
            else:
                if operace == 8:
                    uhelRad = cislo * math.pi / 180
                    vystup = cos(uhelRad) / sin(uhelRad)
