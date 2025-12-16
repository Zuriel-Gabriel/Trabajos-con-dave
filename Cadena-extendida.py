# Función que transforma una palabra de diferentes formas
def cadena_expandida(palabra):

    # Longitud de la palabra
    longitud = len(palabra)

    # Palabra repetida dos veces
    print("doble:", palabra * 2)

    # Longitud total
    print("longitud:", longitud)

    # Palabra sin vocales
    print("sin_vocales:",
          palabra.replace("a","").replace("e","").replace("i","").replace("o","").replace("u","")
                 .replace("A","").replace("E","").replace("I","").replace("O","").replace("U",""))

    # Separar letras con guiones (sin usar join)
    separada = palabra.replace("", "-")[1:-1]
    print("separada:", separada)

    # Palabra al revés usando slicing
    print("invertida:", palabra[::-1])


# Entrada del usuario
palabra = input("Escribe una sola palabra: ")

# Llamada a la función
cadena_expandida(palabra)