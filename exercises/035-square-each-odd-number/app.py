# Your code here
def square_odd_numbers(entrada):
   
    numeros = [int(n) for n in entrada.split(",")]
    
    resultado = []
    for n in numeros:
        if n % 2 != 0:
            resultado.append(n ** 2)
            
    return resultado

print(square_odd_numbers("1,2,3,4,5,6,7,8,9"))