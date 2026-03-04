# Your code here
import math
def factorial(n):
    acum = 1
    for x in range(1, n+1):
        acum = acum * x
    return acum

print(factorial(8))