import os
os.system("cls")

texto = input("ingrese un texto: ")
contador = 0
for letra in texto.lower():
    if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u":
        contador += 1

print(f"El texto tiene {contador} vocales.")

