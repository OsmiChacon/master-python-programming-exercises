# Complete the function to return the swapped digits of a given two-digit integer
def swap_digits(num):
  # Your code here
  x = num // 10
  y = int(num % 10)
  z = str(y) + str(x)
  return int(z)
   
# Invoke the function with any two-digit integer as its argument
print(swap_digits(30))
