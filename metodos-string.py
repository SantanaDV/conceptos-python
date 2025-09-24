#Metodos de string en python
"""Métodos comunes para manipular cadenas de texto (strings) en Python.
Algunos de los métodos más utilizados incluyen:
- .lower(): Convierte todos los caracteres de la cadena a minúsculas.
- .upper(): Convierte todos los caracteres de la cadena a mayúsculas.
- .strip(): Elimina los espacios en blanco al inicio y al final de la cadena.
- .replace(old, new): Reemplaza todas las ocurrencias de 'old' por 'new' en la cadena.
- .split(sep=None): Divide la cadena en una lista utilizando 'sep' como separador. Si no se especifica, utiliza espacios en blanco.
- .join(iterable): Une los elementos de un iterable (como una lista) en una sola cadena, separados por la cadena original.
- .find(sub): Devuelve el índice de la primera ocurrencia de 'sub' en la cadena, o -1 si no se encuentra.
- .format(*args, **kwargs): Formatea la cadena utilizando los argumentos posicionales y de palabra clave proporcionados.
- f-strings (f"texto {variable}"): Permite la interpolación de variables directamente en la cadena.
- len(): Aunque no es un método de string, es una función incorporada que devuelve la longitud de la cadena.
Ejemplos:
"""

# Cadena de ejemplo
cadena = "  Hola, Mundo! Bienvenidos a Python.  "
print(f"Cadena original: '{cadena}'")
# .lower()
print(f"Minúsculas: '{cadena.lower()}'")
# .upper()
print(f"Mayúsculas: '{cadena.upper()}'")
# .strip()
print(f"Sin espacios: '{cadena.strip()}'")
# .replace()
print(f"Reemplazar 'Mundo' por 'Universo': '{cadena.replace('Mundo', 'Universo')}'")
# .split()
print(f"Dividir por espacios: {cadena.split()}")
# .join()
palabras = ["Hola", "a", "todos"]
print(f"Unir palabras: '{' '.join(palabras)}'")
# .find()
print(f"Índice de 'Python': {cadena.find('Python')}")
# .format()
nombre = "Juan"
edad = 30
print("Formato con .format(): 'Mi nombre es {} y tengo {} años.'".format(nombre, edad))
# f-strings
print(f"Formato con f-strings: 'Mi nombre es {nombre} y tengo {edad} años.'")
print(f"Longitud de la cadena: {len(cadena)}")
# Los métodos de string no modifican la cadena original, sino que devuelven una nueva cadena con las modificaciones.
# Las cadenas en Python son inmutables, lo que significa que no se pueden cambiar después de su creación.

#Si quieres seleccionar un caracter especifico de una cadena puedes usar corchetes y el indice del caracter
print(f"Primer caracter de la cadena: '{cadena[0]}'")
#Tambien puedes usar indices negativos para seleccionar caracteres desde el final de la cadena
print(f"Ultimo caracter de la cadena: '{cadena[-1]}'")
#Puedes usar slicing para seleccionar un rango de caracteres de una cadena
print(f"Caracteres del indice 2 al 5: '{cadena[2:6]}'")
#El indice inicial es inclusivo y el indice final es exclusivo
print(f"Caracteres desde el indice 7 hasta el final: '{cadena[7:]}'")
#Si quieres recorrer cada caracter de una cadena puedes usar un bucle for
print("Recorrer cada caracter de la cadena:")
for caracter in cadena:
    print(caracter) 
#Tambien puedes usar enumerate() para obtener el indice y el caracter al mismo tiempo
print("Recorrer cada caracter con su indice:")
for indice, caracter in enumerate(cadena):
    print(f"Indice: {indice}, Caracter: '{caracter}'")
#Puedes usar in para verificar si una subcadena está presente en una cadena
print(f"'Python' está en la cadena: {'Python' in cadena}")
print(f"'Java' está en la cadena: {'Java' in cadena}")
#Puedes usar not in para verificar si una subcadena no está presente en una cadena
print(f"'Java' no está en la cadena: {'Java' not in cadena}")
print(f"'Python' no está en la cadena: {'Python' not in cadena}")
#Puedes usar el operador + para concatenar dos o más cadenas
cadena2 = "Aprendiendo Python es divertido."
print(f"Concatenar cadenas: '{cadena.strip() + ' ' + cadena2}'")
#Puedes usar el operador * para repetir una cadena un número determinado de veces
print(f"Repetir cadena 3 veces: '{cadena.strip() * 3}'")
#Puedes usar f-strings para formatear cadenas de manera más legible y concisa
nombre = "Ana"
ciudad = "Madrid"
print(f"Hola, mi nombre es {nombre} y vivo en {ciudad}.")
#Puedes usar triple comillas para crear cadenas multilínea
multilinea = """Esta es una cadena
multilínea que abarca
varias líneas."""
print(f"Cadena multilínea:\n{multilinea}")
#Puedes usar el método .count(sub) para contar cuántas veces aparece una subcadena
print(f"Contar 'o' en la cadena: {cadena.count('o')}")
#Puedes usar el método .startswith(sub) para verificar si una cadena comienza con una subcadena
print(f"La cadena comienza con '  Hola': {cadena.startswith('  Hola')}")
#Puedes usar el método .endswith(sub) para verificar si una cadena termina con una subcadena
print(f"La cadena termina con 'Python.  ': {cadena.endswith('Python.  ')}")
#Puedes usar el método .capitalize() para convertir el primer caracter de la cadena a mayúscula
print(f"Primera letra en mayúscula: '{cadena.strip().capitalize()}'")
#Puedes usar el método .title() para convertir la primera letra de cada palabra a mayúscula
print(f"Primera letra de cada palabra en mayúscula: '{cadena.strip().title()}'")
#Puedes usar el método .islower() para verificar si todos los caracteres de la cadena están en minúsculas
print(f"Todos los caracteres en minúsculas: {cadena.strip().islower()}")
#Puedes usar el método .isupper() para verificar si todos los caracteres de la cadena están en mayúsculas
print(f"Todos los caracteres en mayúsculas: {cadena.strip().isupper()}")
#Puedes usar el método .isdigit() para verificar si todos los caracteres de la cadena son dígitos
print(f"Todos los caracteres son dígitos: {'12345'.isdigit()}")
print(f"Todos los caracteres son dígitos: {'123a45'.isdigit()}")
#Puedes usar el método .isalpha() para verificar si todos los caracteres de la cadena son letras
print(f"Todos los caracteres son letras: {'Hola'.isalpha()}")
print(f"Todos los caracteres son letras: {'Hola123'.isalpha()}")
#Puedes usar el método .isspace() para verificar si todos los caracteres de la cadena son espacios en blanco
print(f"Todos los caracteres son espacios en blanco: {'   '.isspace()}")
#Con f"{variable}" puedes insertar variables dentro de una cadena de texto

nombre = "Alice"
apellido = "Smith"

nombre_completo = f"{nombre} {apellido}"

print(f"Nombre completo: {nombre_completo}")

#Podemos añadir lo que queramos dentro de las llaves, incluso operaciones
edad = 30
mensaje = f"{nombre} tiene {edad} años y el próximo año tendrá {edad + 1} años."
print(mensaje)
