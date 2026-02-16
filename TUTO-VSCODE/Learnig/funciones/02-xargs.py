# Define una función llamada suma que acepta un número variable de argumentos, representados por *numeros.
def suma(*numeros):
    resultado = 0  # Inicializa una variable resultado en 0.
    for numero in numeros:  # Itera sobre cada número en la lista de argumentos numeros.
        resultado += numero  # Suma cada número al resultado acumulado.
    print(resultado)  # Imprime el resultado final de la suma.


# Llama a la función suma con tres argumentos, lo que generará un error porque la función solo acepta dos argumentos.
suma(2, 5, 7)
# Llama a la función suma con dos argumentos, lo que es correcto y mostrará el resultado de la suma de 2 y 5.
suma(2, 5)
# Llama a la función suma con cinco argumentos, lo que generará un error porque la función solo acepta dos argumentos.
suma(2, 8, 7, 45, 32)
