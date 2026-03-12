datoteka = open("song.txt")

rijeci = {}

for linija in datoteka:
    lista = linija.split()
    
    for rijec in lista:
        if rijec in rijeci:
            rijeci[rijec] += 1
        else:
            rijeci[rijec] = 1

jednom = []

for rijec, broj in rijeci.items():
    if broj == 1:
        jednom.append(rijec)

print("Riječi koje se pojavljuju samo jednom:")
for r in jednom:
    print(r)

print("Ukupno takvih riječi:", len(jednom))