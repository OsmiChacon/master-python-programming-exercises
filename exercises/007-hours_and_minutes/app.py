def hours_minutes(seconds):
  xhora = int(seconds/3600)
  ymin = int((seconds % 3600) * (1/60))
  return (xhora, ymin)

# Invoke the function and pass any integer as its argument
print(hours_minutes(3900))
