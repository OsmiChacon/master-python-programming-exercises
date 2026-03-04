# Your code here
import math
def list_and_tuple(*n):
    lista_strings = []
    for i in n:
        lista_strings.append(str(i))
    tupla_strings = tuple(lista_strings)
    
    return lista_strings, tupla_strings

print(list_and_tuple(1, 2, 3, 4, 5))

