buscar = 10
for numero in range(5): # range = iterable
    print(numero)
    if numero == buscar:
        print("encontrado", buscar)
        break
else:
    print("no encontre el numero buscado :c")

for char in "ultimate python":
    print(char)