import os
os.system("cls")

opcion = 0

while opcion != 4:
    print("\n----- MENÚ -----")
    print("1. Python")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. Salir")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        print("Seleccionó Python.")
    elif opcion == 2:
        print("Seleccionó Resta.")
    elif opcion == 3:
        print("Seleccionó Multiplicación.")
    elif opcion == 4:
        print("Saliendo del programa...")
    else:
        print("Opción no válida.")