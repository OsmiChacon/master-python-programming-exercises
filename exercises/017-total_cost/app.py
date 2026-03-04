# Complete the function to return the total cost in dollars and cents of (n) cupcakes
import math
def total_cost(d, c, n):
    x = d * n
    y = c * n
    return (x,y)


# Invoke the function with three integers: total_cost(dollars, cents, number_of_cupcakes)
print(total_cost(15,22,4))
