# Complete the function to return how many hours and minutes are displayed on the 24h digital clock
def digital_clock(n):
  x = (n // 60)
  y = (n % 60)
  return (x, y)

# Invoke the function with any integer (minutes after midnight)
print(digital_clock(150))
