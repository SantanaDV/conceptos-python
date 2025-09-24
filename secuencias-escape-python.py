# Las secuencias de escape en Python son caracteres especiales que se utilizan para representar ciertos caracteres dentro de una cadena de texto.
"""Secuencias de escape en Python.
Las secuencias de escape comienzan con una barra invertida (\) seguida de un carácter específico que indica la acción a realizar.
Las secuencias de escape más comunes incluyen:
- \n: Nueva línea
- \t: Tabulación
- \\: Barra invertida
- \': Comilla simple
- \": Comilla doble
- \r: Retorno de carro
- \b: Retroceso
- \f: Avance de página
- \v: Tabulación vertical
Ejemplos:"""

print("Secuencias de escape en Python:")
# Nueva línea
print("Hola,\nMundo!")  # Salto de línea
# Tabulación
print("Hola,\tMundo!")  # Tabulación
# Barra invertida
print("Ruta de archivo: C:\\Usuarios\\Nombre")  # Barra invertida
# Comilla simple
print('Comilla simple: It\'s a beautiful day!')  # Comilla simple
# Comilla doble
print("Comilla doble: She said, \"Hello!\"")  # Comilla doble
# Retorno de carro
print("Primera línea.\rSegunda línea.")  # Retorno de carro
# Retroceso
print("Hola, Mundo!\b")  # Retroceso
# Avance de página
print("Primera línea.\fSegunda línea.")  # Avance de página
# Tabulación vertical
print("Primera línea.\vSegunda línea.")  # Tabulación vertical

# Puedes usar r"cadena" para crear cadenas sin procesar (raw strings) donde las secuencias de escape no se interpretan
print(r"Cadena sin procesar: C:\Usuarios\Nombre\nueva_carpeta")
# Puedes usar triple comillas para crear cadenas multilínea sin necesidad de usar \n
multilinea = """Esta es una cadena
multilínea que abarca
varias líneas."""
print(f"Cadena multilínea:\n{multilinea}")
# Puedes combinar secuencias de escape para lograr efectos específicos
print("Combinación de secuencias de escape:\n\t- Elemento 1\n\t- Elemento 2\n\t- Elemento 3")
print("Fin de las secuencias de escape.\n")
print("\n")
