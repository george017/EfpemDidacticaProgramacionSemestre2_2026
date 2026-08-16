import os
os.system("cls")
# Solicitar datos
tipo_usuario = input("Ingrese el tipo de usuario (estudiante/instructor): ").lower()
credencial = input("¿La credencial está activa? (si/no): ").lower()
hora = int(input("Ingrese la hora actual (0-23): "))
alerta = input("¿Existe alerta de seguridad? (si/no): ").lower()

# Verificar las condiciones
if alerta == "si":
    print("NO puede ingresar.")
    print("Razón: existe una alerta de seguridad.")

elif credencial != "si":
    print("NO puede ingresar.")
    print("Razón: la credencial no está activa.")

elif tipo_usuario == "estudiante":
    if hora >= 7 and hora <= 18:
        print("Puede ingresar al laboratorio.")
    else:
        print("NO puede ingresar.")
        print("Razón: los estudiantes pueden ingresar entre las 7 y las 18 horas.")

elif tipo_usuario == "instructor":
    if hora >= 6 and hora <= 21:
        print("Puede ingresar al laboratorio.")
    else:
        print("NO puede ingresar.")
        print("Razón: los instructores pueden ingresar entre las 6 y las 21 horas.")

else:
    print("NO puede ingresar.")
    print("Razón: tipo de usuario no válido.")