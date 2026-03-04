# Your code here
def divisible_binary(entrada):
    lista_binarios = entrada.split(",")
    
    resultado = []
    for binario in lista_binarios:
        numero_decimal = int(binario, 2)
        if numero_decimal % 5 == 0:
            resultado.append(binario)
    return ",".join(resultado)
print(divisible_binary("0100,0011,1010,1001"))