def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

def suma_naturales(m):
    if m <= 0:
        return f"{m} no es un numero natural"
    elif m == 1:
        return 1
    else:
        return m + suma_naturales(m-1)

def fibonacci(f):
    if f <= 0:
        return 0
    elif f == 1:
        return 1
    else:
        return fibonacci(f-1) + fibonacci(f-2)


def contar_letra(palabra, letra, indice=0):
    if indice == len(palabra):
        return 0

    if palabra[indice] == letra:
        return 1 + contar_letra(palabra, letra, indice+1)
    else:
        return contar_letra(palabra, letra, indice+1)

def invertir_texto(cadena):
        if len(cadena) <= 1:
            return cadena
        return invertir_texto(cadena[1:]) + cadena[0]

def potencia(base, exponente):
    if exponente == 0:
        return 1
    return base * potencia(base, exponente - 1)


while True:
    print("1. Calcular el factorial de un numero")
    print("2. Suma de los primeros N numeros naturales")
    print("3. Calcular el n-esimo numero de Fibonacci")
    print("4. Contar cuantas veces aparece una letra en una palabra")
    print("5. Invertir una cadena de texto")
    print("6. Calcular la potencia de un numero")
    print("7. Salir del programa")

    opcion = int(input("Ingrese una opcion del menu: "))
    match opcion:
        case 1:
            print("--FACTORIAL--")
            numfact = int(input("Ingrese el numero para calcular el factorial: "))
            print(f"El factorial de {numfact} es: {factorial(numfact)}")

        case 2:
            print("--SUMA--")
            numsumanaturales = int(input("Ingrese un numero para sumar todos los naturales: "))
            print(f"Suma de {numsumanaturales} es: {suma_naturales(numsumanaturales)}")

        case 3:
            print("--NUMERO DE FIBONACCI--")
            numfib = int(input("Ingrese un numero para sucesion de Fibonacci: "))
            print(f"La sucesion de fibonacci de {numfib} es: {fibonacci(numfib)}")

        case 4:
            print("--NUMERO DE VECES QUE APARECE UNA LETRA EN UNA PALABRA--")
            palabra = input("Ingrese una palabra: ")
            letra = input("Ingrese la letra a buscar: ")
            cantidad = contar_letra(palabra, letra)

            print(f"La letra {letra} aparece {cantidad} en la palabra {palabra}")

        case 5:
            print("--INVERTIR CADENA DE TEXTO--")
            palabrainvertir = input("Ingrese una cadena de texto para invertir: ")
            invertido = invertir_texto(palabrainvertir)
            print(f"La palabra {palabrainvertir} invertida es: {invertido}")

        case 6:
            print("--CALCULAR LA POTENCIA DE UN NUMERO--")
            base = int(input("Ingrese la base: "))
            exponente = int(input("Ingrese el exponente (entero positivo): "))

            resultado = potencia(base, exponente)
            print(f"{base} elevado a {exponente} = {resultado}")

        case 7:
            print("Saliendo del programa... adios :)")
            break
        case _:
            print("Opcion no valida, intente nuevamente.")