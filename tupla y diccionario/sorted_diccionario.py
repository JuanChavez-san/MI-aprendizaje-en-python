#¿Deseas que la salida este ordenada? Solo hay que agregar al bucle for lo siguiente:

dictionary = {"cat": "gato", "perro": "chien", "caballo": "cheval"}
words = ['gato', 'león', 'caballo']

for word in sorted(words):
    if word in dictionary:
        print(word, "->", dictionary[word])
    else:
        print(word, "no está en el diccionario")