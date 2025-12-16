# Función que da formato a un número en texto
def formato_numerico(numero):

    # Se separa el número en una lista de caracteres usando split
    digitos = numero.split()

    # Se colocan guiones entre cada dígito
    print("con_guiones:", "-".join(numero))

    # Se muestran los primeros 2 dígitos usando slicing
    print("primeros_2:", numero[:2])

    # Se muestran los últimos 2 dígitos usando slicing
    print("ultimos_2:", numero[-2:])

    # Se invierte el número usando slicing
    print("invertido:", numero[::-1])

    # Se muestra en mayúsculas (aunque no cambia)
    print("mayusculas:", numero.upper())

    # Se muestra en minúsculas (aunque no cambia)
    print("minusculas:", numero.lower())


# Entrada del usuario
numero = input("Escribe un número: ")

# Llamada a la función
formato_numerico(numero)