import os
os.system("cls")
cantidad = int(input("¿Cuántos números desea ingresar?: "))
suma = 0
for i in range(cantidad):
    numero = float(input(f"Ingrese el número {i+1}: "))
    suma += numero
promedio = suma / cantidad
print(f"El promedio es: {promedio:.2f}")