# Your code here
def sequence_of_words(entrada):
    lista_palabras = entrada.split(",")
    lista_palabras.sort()
    resultado = ",".join(lista_palabras)
    return resultado

print(sequence_of_words("without,hello,bag,world"))