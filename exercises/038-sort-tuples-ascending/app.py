from operator import itemgetter

# Your code here
def sort_tuples_ascending(lista_strings):
    lista_tuplas = []
    for item in lista_strings:
     
        lista_tuplas.append(tuple(item.split(",")))
    
    lista_ordenada = sorted(lista_tuplas, key=itemgetter(0, 1, 2))
    
    return lista_ordenada
print(sort_tuples_ascending(['Tom,19,80', 'John,20,90', 'Jony,17,91', 'Jony,17,93', 'Jason,21,85']))