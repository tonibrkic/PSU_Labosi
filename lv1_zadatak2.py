try:
    broj = float(input("Unesite ocjenu (0.0 - 1.0): "))

    if broj < 0.0 or broj > 1.0:
        print("Greška: broj mora biti između 0.0 i 1.0")

    elif broj >= 0.9:
        print("Ocjena: A")

    elif broj >= 0.8:
        print("Ocjena: B")

    elif broj >= 0.7:
        print("Ocjena: C")

    elif broj >= 0.6:
        print("Ocjena: D")

    else:
        print("Ocjena: F")

except:
    print("Greška: niste unijeli broj")