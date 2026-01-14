
palabra_secreta = "chupacabra"

while True:
    palabra = input("Ingresa la palabra para salir del bucle: ")
    if palabra == palabra_secreta:
        break
print ("Has acertado la palabra correcta")




# Pedir al usuario que ingrese una palabra
user_word = input("Dame una palabra: ")

# Convertir la palabra a mayúsculas
user_word = user_word.upper()

# Recorrer cada letra de la palabra
for letter in user_word:
    # Si la letra es una vocal, se omite
    if letter in "AEIOU":
        continue
    # Imprimir las letras no consumidas, una por línea
    print(letter)
