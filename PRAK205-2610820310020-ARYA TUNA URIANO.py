A = int(input("A: "))
B = int(input("B: "))
C = ((B ** 2) - (A ** 2)) ** (1/2)

print("Alas = ", int(C), "cm")
print("Tinggi = ", int(A), "cm")
print("Miring = ", int(A + B + C), "cm")
Luas = (A * C) / 2
print("Luas = ", int(Luas), "cm^2")
