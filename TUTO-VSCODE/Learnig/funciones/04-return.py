def suma(a, b):
    resultado = a + b
    return resultado #devuelve el resultado de la suma de a y b

c = suma(1, 2) #asigna a la variable c el valor devuelto por la función suma al pasarle los argumentos 1 y 2
d = suma(c, 2) #asigna a la variable d el valor devuelto por la función suma al pasarle los argumentos c y 2

print(d) #imprime el valor de d, que es el resultado de la suma de c y 2