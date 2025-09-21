"""Tipos de datos basicos en Python.

Los tipos de datos básicos en Python incluyen:
- int: Enteros (números sin parte decimal).
- float: Números de punto flotante (números con parte decimal).
- str: Cadenas de texto (secuencias de caracteres), se usa '' o "" .
- bool: Booleanos (valores de verdad: True o False).
- NoneType: Tipo especial que representa la ausencia de valor (None).
Ejemplos:

"""
print("Tipos de datos básicos en Python:")
# Entero
entero = 42
print(f"Entero: {entero}, Tipo: {type(entero)}")
# Flotante
flotante = 3.14
print(f"Flotante: {flotante}, Tipo: {type(flotante)}")
# Cadena de texto
cadena = "Hola, Mundo!"
print(f"Cadena: {cadena}, Tipo: {type(cadena)}")
# Booleano
booleano = True
print(f"Booleano: {booleano}, Tipo: {type(booleano)}")
# NoneType
nulo = None
print(f"NoneType: {nulo}, Tipo: {type(nulo)}")

"""Podemos encadenar tipos de datos en un solo print"""

print(f"Ejemplo combinado: {entero}, {flotante}, {cadena}, {booleano}, {nulo}")


# type() nos permite conocer el tipo de dato de una variable
# Las variaables en Python son dinámicas, es decir, no es necesario declarar su tipo explícitamente.
# las variables en python no pueden empezar con un número ni contener espacios o caracteres especiales (excepto el guion bajo _).
# Tambien son case-sensitive, es decir, diferencia entre mayúsculas y minúsculas.
