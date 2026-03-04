def apple_sharing(n,k):
  x = int(k/n)
  y = k%n
  return (x, y)
 
print(apple_sharing(6,50))
