import os
from math import sqrt
os.system("cls")
numero1 =float(input("Ingrese número uno:"))
numero2 =float(input("Ingrese número uno:"))
numero3 =float(input("Ingrese número uno:"))
suma =numero1+numero2+numero3
print(f"La suma es: {suma}")
print(f"La raíz cuadrada de la suma es: {sqrt(suma):.2f}")
if suma % 5 == 0:
    print(f"La suma ({suma}) es múltiplo de 5.")
else:
    print(f"La suma ({suma}) no es múltiplo de 5.")
