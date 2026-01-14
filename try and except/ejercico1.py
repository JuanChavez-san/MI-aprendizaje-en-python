try:
    numero = int(input("Ingresa un número para dividir entre 10: "))
    resultado = 10 / numero
    print("Resultado:", resultado)
except ZeroDivisionError:
    print("Error: no se puede dividir entre cero")



