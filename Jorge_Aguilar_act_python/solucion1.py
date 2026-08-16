import os
os.system("cls")
#solicitar el precio
precio =float(input("Ingrese el precio del producto:"))
# Determinar el porcentaje de descuento
if precio <= 100:
    descuento = 0.05
elif precio <= 200:
    descuento = 0.10
elif precio <= 500:
    descuento = 0.15
elif precio <= 800:
    descuento = 0.20
else:
    descuento = 0.25
# Calcular el monto del descuento
monto_descuento = precio * descuento
# Calcular el precio final
precio_final = precio - monto_descuento
# Mostrar resultados
print("\n--- RESULTADO ---")
print(f"Precio original: Q{precio:.2f}")
print(f"Descuento: {descuento * 100:.0f}%")
print(f"Monto del descuento: Q{monto_descuento:.2f}")
print(f"Precio final: Q{precio_final:.2f}")