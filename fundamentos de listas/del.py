hat_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  # Esta es una lista existente de números ocultos en el sombrero

# Paso 1: escribe una línea de código que solicite al usuario
# reemplazar el número de en medio con un número entero ingresado por el usuario
user_input = int(input("Ingresa un número entero para reemplazar el número del medio: "))

# Paso 2: escribe aquí una línea de código que elimine el último elemento de la lista
numero_eliminado = hat_list[-1] # sel elimina el ultimo numero y se guarda en una variable oara despues mostrarlo al usuario
del hat_list[-1]

#sae establece la posición del número del medio y se reemplaza con el valor ingresado por el usuario
hat_list[4]  = user_input 






# Paso 3: escribe aquí una línea de código que imprima la longitud de la lista existente y el numero que se eliminó.

print("el numero que se elimino es: ", numero_eliminado)
print ("la nueva lista es: ")
print(hat_list)