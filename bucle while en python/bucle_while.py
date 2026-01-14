secret_number = 777

print(
"""
+================================+
| ¡Bienvenido a mi juego, muggle!|
| Introduce un número entero     |
| y adivina qué número he        |
| elegido para ti.               |
|¿Cuál es el número secreto?     |
+================================+
""")
user_input = int(input("Introduce un número: "))
while user_input != secret_number:
    print("¡Ja, ja! ¡Estás atrapado en mi bucle!")
    user_input = int(input("Introduce otro número: "))
print("¡Bien hecho, muggle! ¡Has escapado del bucle! Acertaste el número secreto.")