import os
os.system("cls")
texto = input("Ingrese el texto: ")
if len(texto) == 0:
    print("No ingresó ningún texto.")
else:
    if texto[0] == texto[-1]:
        print("El primer y el último carácter son iguales.")
    else:
        print("El primer y el último carácter son diferentes.")

if len(texto) % 2 == 0:
    print("La longitud del texto es par.")
else:
    print("La longitud del texto es impar.")