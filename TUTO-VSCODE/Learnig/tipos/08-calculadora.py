n1 = input("Ingrese el primer número: ")
n2 = input("Ingrese el segundo número: ")

n1 = int(n1) #  Convertir a entero
n2 = int(n2) #  Convertir a entero

suma = n1 + n2 #  Suma
resta = n1 - n2 #  Resta
multiplicacion = n1 * n2
division = n1 / n2
print("Suma: ", suma)
print("Resta: ", resta)
print("Multiplicación: ", multiplicacion)
print("División: ", division)

mensaje = f"""
Para los números {n1} y {n2},
el resultado de la suma es {suma},
el resultado de la resta es {resta},
el resultado de la multiplicación es {multiplicacion}
el resultado de la división es {division}
"""
print(mensaje)

