# Your code here
import math
def squares_dictionary(n):
    dict = {}
    for i in range (1, n + 1):
        dict[i] = i ** 2
    return dict

print (squares_dictionary(5))
     