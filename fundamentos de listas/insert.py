
#### insert ()
# Adiciona um elemento en una posición específica de la lista

my_list2 = [1,2,3,4,5,6,7,8,9,10]  # Creando una lista 

position = int(input("Ingresa la posición donde deseas insertar un nuevo número (0-10): "))
new_number = int(input("Ingresa el número que deseas insertar: "))

my_list2.insert(position -1 , new_number)
print("Lista actualizada:", my_list2)
