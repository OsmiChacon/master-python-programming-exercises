# Complete the function to return the first digit to the right of the decimal point
def first_digit(num):
  x = num * 10
  y = x % 10
  return int(y)


# Invoke the function with a positive real number. ex. 34.33
print(first_digit(123.45))
