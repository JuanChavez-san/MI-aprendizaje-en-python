


school_class = {}

while True:
    name = input("Ingresa el nombre del estudiante: ")
    if name == '':
        break

    try:
        score = int(input("Ingresa la calificación del estudiante (0-10): "))
    except ValueError:
        print("Entrada inválida: ingresa un número entero.")
        continue

    if score not in range(0, 11):
        print("Calificación fuera de rango. Intenta de nuevo.")
        continue

    if name in school_class:
        school_class[name] += (score,)
    else:
        school_class[name] = (score,)

for name in sorted(school_class.keys()):
    adding = 0
    counter = 0
    for score in school_class[name]:
        adding += score
        counter += 1
    print(name, ":", adding / counter)
