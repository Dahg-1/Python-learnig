print("""
      Bienvenido a la calculadora v8.0

      Para salir escribe Salir
      
      Las operaciones son:
      1. Suma
      2. Resta
      3. Multiplicación
      4. División

      """)
while True:
    n1 = input("Ingrese el primer número: ")
    op = input("Ingrese la operación a realizar (1/2/3/4): ")
    n2 = input("Ingrese el segundo número: ")
    
    if n1 == "salir" or n2 == "salir" or op == "salir":
        print("Saliendo de la calculadora...")
        break

    n1 = int(n1)
    n2 = int(n2)
    if op == "1" or op == "suma":
        resultado = n1 + n2
        operacion = "suma"
    if op == "2" or op == "resta":
        resultado = n1 - n2
        operacion = "resta"
    if op == "3" or op == "multiplicacion":
        resultado = n1 * n2
        operacion = "multiplicación"
    if op == "4" or op == "division":
        resultado = n1 / n2
        operacion = "división"
    print(f"El resultado de la {operacion} entre {n1} y {n2} es: {resultado}")

    #  no logre darle formato al mensaje de salida