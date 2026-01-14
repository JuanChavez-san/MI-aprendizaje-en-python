tuple_1 = (1, 2, 4, 8)
tuple_2 = 1., .5, .25, .125
## cada elmento de una tupla puede ser de distinto (punto flotante, entero, cadena, o cualquier otro tipo de dato)


my_tuple = (1, 10, 100, 1000) ####para usar una tupla se puede usar como en las listas
#la unica diferencia es que aqui se usasn parentesis en lugar de corchetes

print(my_tuple[0])
print(my_tuple[-1])
print(my_tuple[1:])
print(my_tuple[:-2])

for elem in my_tuple:
    print(elem)
