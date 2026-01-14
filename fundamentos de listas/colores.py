my_list = ["blanco", "purpura", "azul", "amarillo", "verde"]

print ("Lista de colores: ", my_list)


while True:
    nuevo_color = input("Ingresa un nuevo color para agregar a la lista: ")
    my_list.append(nuevo_color)
    print("Lista actualizada:", my_list)

    cancelador = int(input("¿Quieres seguir agregando colores ? 1 = sí / 2 = no: "))
    print("Lista final:", my_list)
    if cancelador == 2:
        break
