# Se pide al usuario su nombre completo
Nombre = input("Ingresa tu Nombre completo: ")

# Se eliminan los espacios del nombre
sin_espacios = Nombre.replace(" ", "")

# Se muestra el nombre sin espacios y su cantidad de caracteres
print(f"Sin espacios: {sin_espacios} ({len(sin_espacios)} caracteres)")

# Se muestra el nombre tal como fue escrito
print(f"Nombre como lo escribiste: {Nombre}")

# Se muestra el nombre en mayúsculas
print(f"Nombre con mayúsculas: {Nombre.upper()}")

# Se muestra el nombre en minúsculas
print(f"Nombre con minúsculas: {Nombre.lower()}")

# Se muestra el nombre al revés usando slicing
print(f"Nombre invertido: {Nombre[::-1]}")

# Se muestran las primeras 3 letras del nombre
print(f"Primeras 3 letras: {Nombre[:3]}")

# Se muestran las últimas 3 letras del nombre
print(f"Últimas 3 letras: {Nombre[-3:]}")
