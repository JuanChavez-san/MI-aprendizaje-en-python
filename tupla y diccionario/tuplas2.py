my_tuple = (1, 10, 100)

t1 = my_tuple + (1000, 10000) #el ellemento se agregara al la tupla gracias a "+"
t2 = my_tuple * 3 #el elemento se repetira 3 veces gracias a "*"

print(len(t2))
print(t1)
print(t2)
#los operadores in y not in funcionan de la misma manera que en las listas
print(10 in my_tuple)
print(-10 not in my_tuple)

