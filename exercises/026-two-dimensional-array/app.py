# Your code here
def two_dimensional_list(x,y):
    lista_bidi = []
    for i in range(x):
        fila = []
        for j in range (y):
            fila.append(i * j)
        lista_bidi.append(fila)
    return lista_bidi

print(two_dimensional_list(3,5))

#OTRA FORMA MÁS RESUMIDA:

def two_dimensional_list_pro(x, y):
    return [[i * j for j in range(y)] for i in range(x)]