nilai = int(input("Masukkan nilai Anda: "))

if nilai >= 80 and nilai <= 100:
    predikat = "A"
elif nilai >= 70 and nilai <= 79:
    predikat = "B"
elif nilai >= 60 and nilai <= 69:
    predikat = "C"
elif nilai >= 31 and nilai <= 59:
    predikat = "D"
elif nilai >= 0 and nilai <= 30:
    predikat = "E"
else:
    predikat = "Nilai tidak valid"

print("Predikat :", predikat)
