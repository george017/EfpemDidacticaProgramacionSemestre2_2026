import os
os.system("cls")

numero_secreto = 25
numero = 0

while numero != numero_secreto:
    numero = int(input("Adivine el número secreto: "))

    if numero > numero_secreto:
        print("El número ingresado es mayor que el número secreto.")
    elif numero < numero_secreto:
        print("El número ingresado es menor que el número secreto.")

print("¡Felicidades! Adivinó el número secreto.")