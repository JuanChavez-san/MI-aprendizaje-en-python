#### append ()
# Adiciona um elemento al final da lista

my_list = [2, 4, 6, 8, 10]  # Creando una lista

print("Lista de 2 en 2:", my_list)

while True:
    nuevo_numero = int(input("Agrega el número siguiente: "))
    my_list.append(nuevo_numero)  # se añade al final de la lista


    cancelador = int(input("¿Quieres seguir? 1 = sí / 2 = no: "))
    print("Lista final:", my_list)
    if cancelador == 2:
        break
