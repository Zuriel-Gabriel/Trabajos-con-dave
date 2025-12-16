#Word Splitter
# Función que extrae diferentes partes de un texto
def extractor_segmentos(texto):
    # Muestra los primeros 5 caracteres
    print("primeros_5:", texto[:5])

    # Muestra los últimos 5 caracteres
    print("ultimos_5:", texto[-5:])

    # Muestra los caracteres en posiciones pares
    print("posiciones_pares:", texto[::2])

    # Muestra los caracteres en posiciones impares
    print("posiciones_impares:", texto[1::2])


# Se pide un texto largo al usuario
TEXTO = input("Ingresa un texto largo: ")

# Se llama a la función con el texto ingresado
extractor_segmentos(TEXTO)
