def total_euro(sati, eura_po_satu):
    return sati * eura_po_satu

sati = float(input("Radni sati: "))
eura_po_satu = float(input("eura/h: "))

ukupno = total_euro(sati, eura_po_satu)

print("Ukupno:", ukupno, "eura")


