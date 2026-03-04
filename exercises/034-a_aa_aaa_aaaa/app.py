# Your code here
def computed_value(a):
    n1 = str(a)
    n2 = n1 + n1
    n3 = n1 + n1 + n1
    n4 = n1 + n1 + n1 + n1
    
    resultado = int(n1) + int(n2) + int(n3) + int(n4)
    
    return resultado

print(computed_value(9))