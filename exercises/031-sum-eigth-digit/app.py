# Your code here
def all_digits_even():
    resultado = []
    for numero in range(1000, 3001):
        s = str(numero)
        
        if (int(s[0]) % 2 == 0 and 
            int(s[1]) % 2 == 0 and 
            int(s[2]) % 2 == 0 and 
            int(s[3]) % 2 == 0):
            resultado.append(s)

    return ",".join(resultado)

print(all_digits_even())