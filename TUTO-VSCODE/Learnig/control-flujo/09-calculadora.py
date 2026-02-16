print("""
      Bienvenido a la calculadora v8.0

      Para salir escribe Salir
      
      Las operaciones son:
      1. Suma
      2. Resta
      3. Multiplicación
      4. División

      """)

resultado = ""
while True:
    if not resultado:
        resultado = input("ingrese numero: ")
        if resultado.lower() == "salir":
            print("Saliendo de la calculadora...")
            break
        resultado = int(resultado)
    op = input("ingrese operacion (+, -, *, /): ")
    if op.lower() == "salir":
        print("Saliendo de la calculadora...")
        break
    n2 = input("ingrese numero: ")
    if op.lower() == "salir":
        print("Saliendo de la calculadora...")
        break
    n2 = int(n2)

    if op.lower() == "+" or op.lower() == "suma":
        resultado += n2
    elif op.lower() == "-" or op.lower() == "resta":
        resultado -= n2
    elif op.lower() == "*" or op.lower() == "multiplicacion":
        resultado *= n2
    elif op.lower() == "/" or op.lower() == "division":
        resultado /= n2
    else:
        print("Operación no reconocida")
        break

    print(f"El resultado es: {resultado}")