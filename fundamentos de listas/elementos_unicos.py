my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
#
# Escribe tu código aquí.
#
unique_list = []
for element in my_list:
    if element not in unique_list:
        unique_list.append(element)
my_list = unique_list

print("La lista con elementos únicos:")
print(my_list)

