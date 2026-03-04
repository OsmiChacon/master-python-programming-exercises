# Complete the function "digits_sum" so that it prints the sum of a three-digit number
def digits_sum(num):
  x = (num // 100) % 10
  y = (num // 10) % 10
  z = num % 10
  m = x + y + z
  return (m) 


# Invoke the function with any three-digit number
print(digits_sum(123))
