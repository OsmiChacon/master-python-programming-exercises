# Complete the function to return the tens digit and the units digit of any interger
def two_digits(number):
  x = (number // 10)
  y = int(number % 10)
  return (x, y)
   

# Invoke the function with any two digit integer as its argument
print(two_digits(79))
