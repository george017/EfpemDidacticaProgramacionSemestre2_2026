import os
os.system("cls")
numero_tabla = int(input("Ingresar número de la tabla: "))

for i in range(10, 0, -1):
    print(f"{numero_tabla} x {i} = {numero_tabla * i}")