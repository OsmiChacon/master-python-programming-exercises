# Complete the function to return the respective number of the century
import math
def century(year):
  res = math.ceil(year / 100)
  return int (res)

# Invoke the function with any given year
print(century(1994))
