def my_function():
    global var #se define el var como global
    var = 2 #el valor de glboal sera dos 
    print("¿Conozco a aquella variable?", var)


var = 1
my_function()
print(var)

