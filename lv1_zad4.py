ime = input("Ime datoteke: ")

datoteka = open(ime)

zbroj = 0
broj = 0

for linija in datoteka:
    if linija.startswith("X-DSPAM-Confidence:"):
        vrijednost = float(linija.split(":")[1])
        zbroj += vrijednost
        broj += 1

prosjek = zbroj / broj

print("Average X-DSPAM-Confidence:", prosjek)