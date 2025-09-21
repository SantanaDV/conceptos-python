# Tipos de operadores en Python
"""Operadores en Python.
Los operadores en Python se utilizan para realizar operaciones sobre variables y valores.
Los tipos de operadores incluyen:
- Aritméticos: +, -, *, /, %, **, //
- De asignación: =, +=, -=, *=, /=, %=, **=, //=
- De comparación: ==, !=, >, <, >=, <=
- Lógicos: and, or, not
- De identidad: is, is not
- De pertenencia: in, not in
- Bit a bit: &, |, ^, ~, <<, >>
Ejemplos:"""
# Aritméticos
a = 10
b = 3
print("Operadores Aritméticos:")
print(f"Suma: {a} + {b} = {a + b}")
print(f"Resta: {a} - {b} = {a - b}")
print(f"Multiplicación: {a} * {b} = {a * b}")
print(f"División: {a} / {b} = {a / b}")
print(f"Módulo: {a} % {b} = {a % b}")
print(f"Exponente: {a} ** {b} = {a ** b}")
print(f"División entera: {a} // {b} = {a // b}")

print("Podemos multiplicar cadenas: " + "Hola " * 3)
# De asignación
print("\nOperadores de Asignación:")
print(f"a = {a}, b = {b}")
c = a  # Asignación simple
print(f"Asignación: c = a -> c = {c}")
c += b  # c = c + b
print(f"c += b -> c = {c}")
c -= b  # c = c - b
print(f"c -= b -> c = {c}")
c *= b  # c = c * b
print(f"c *= b -> c = {c}")
c /= b  # c = c / b
print(f"c /= b -> c = {c}")
c %= b  # c = c % b
print(f"c %= b -> c = {c}")
c **= b  # c = c ** b
print(f"c **= b -> c = {c}")
c //= b  # c = c // b
print(f"c //= b -> c = {c}")
# De comparación
print("\nOperadores de Comparación:")
print(f"{a} == {b} -> {a == b}")
print(f"{a} != {b} -> {a != b}")
print(f"{a} > {b} -> {a > b}")
print(f"{a} < {b} -> {a < b}")
print(f"{a} >= {b} -> {a >= b}")
print(f"{a} <= {b} -> {a <= b}")
# Lógicos
print("\nOperadores Lógicos:")
x = True
y = False
print(f"{x} and {y} -> {x and y}")
print(f"{x} or {y} -> {x or y}")
print(f"not {x} -> {not x}")  # Lo contrario de x
# De identidad
print("\nOperadores de Identidad:")
list1 = [1, 2, 3]
list2 = list1
list3 = [1, 2, 3]
print(f"list1 is list2 -> {list1 is list2}")
print(f"list1 is list3 -> {list1 is list3}")
print(f"list1 is not list3 -> {list1 is not list3}")
# De pertenencia
print("\nOperadores de Pertenencia:")
frutas = ['manzana', 'banana', 'cereza']
print(f"'banana' in frutas -> {'banana' in frutas}")
print(f"'pera' not in frutas -> {'pera' not in frutas}")
# Bit a bit
print("\nOperadores Bit a Bit:")
x = 5  # En binario: 0101
y = 3  # En binario: 0011
print(f"{x} & {y} -> {x & y} (AND bit a bit)")
print(f"{x} | {y} -> {x | y} (OR bit a bit)")
print(f"{x} ^ {y} -> {x ^ y} (XOR bit a bit)")
print(f"~{x} -> {~x} (NOT bit a bit)")
print(f"{x} << 1 -> {x << 1} (Desplazamiento a la izquierda)")
print(f"{x} >> 1 -> {x >> 1} (Desplazamiento a la derecha)")
# Nota: Los operadores de identidad y pertenencia son más comunes en estructuras de datos como listas, tuplas y diccionarios.
# Los operadores bit a bit se utilizan principalmente en operaciones a nivel de bits, como en programación de bajo nivel o manipulación de datos binarios.
# Es importante entender el contexto y el tipo de datos con los que se está trabajando para utilizar los operadores de manera efectiva.
# Al combinar diferentes tipos de operadores, es crucial considerar la precedencia y asociatividad para evitar errores lógicos en las expresiones.
# La precedencia de los operadores determina el orden en que se evalúan las expresiones. Por ejemplo, los operadores aritméticos tienen mayor precedencia que los operadores de comparación.
# La asociatividad determina el orden en que se evalúan los operadores del mismo nivel de precedencia. Por ejemplo, los operadores aritméticos son asociativos de izquierda a derecha.
# Para evitar confusiones, es recomendable usar paréntesis para agrupar expresiones y clarificar el orden de evaluación.
