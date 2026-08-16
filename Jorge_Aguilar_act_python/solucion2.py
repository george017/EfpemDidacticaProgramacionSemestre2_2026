import os
os.system("cls")
texto1 = input("Ingrese el primer texto: ")
texto2 = input("Ingrese el segundo texto: ")
texto3 = input("Ingrese el tercer texto: ")

if len(texto1) >= len(texto2) and len(texto1) >= len(texto3):
    print("El texto con mayor cantidad de caracteres es:", texto1)
    print("Cantidad de caracteres:", len(texto1))

elif len(texto2) >= len(texto1) and len(texto2) >= len(texto3):
    print("El texto con mayor cantidad de caracteres es:", texto2)
    print("Cantidad de caracteres:", len(texto2))

else:
    print("El texto con mayor cantidad de caracteres es:", texto3)
    print("Cantidad de caracteres:", len(texto3))