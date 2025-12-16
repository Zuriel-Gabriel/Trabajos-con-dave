def formato_numerico(numero):
    longitud = len(numero)

    print("con_guiones:", "-".join(numero))
    print("primeros_2:", numero[:1 + 1])        # 1 + 1 = 2
    print("ultimos_2:", numero[longitud - 2:])  # resta
    print("invertido:", numero[::-1])
    print("mayusculas:", numero.upper())
    print("minusculas:", numero.lower())


numero = input("Escribe un número: ")
formato_numerico(numero)
