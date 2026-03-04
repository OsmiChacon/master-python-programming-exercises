# Your code here
import math

def compute_robot_distance(movimientos):
    x, y = 0, 0
    
    for mov in movimientos:
        partes = mov.split()
        direccion = partes[0]
        pasos = int(partes[1])
        
        if direccion == "UP":
            y += pasos
        elif direccion == "DOWN":
            y -= pasos
        elif direccion == "LEFT":
            x -= pasos
        elif direccion == "RIGHT":
            x += pasos
            
    distancia = math.sqrt(x**2 + y**2)
    
    return round(distancia)

print(compute_robot_distance(["UP 5", "DOWN 3", "LEFT 3", "RIGHT 2"]))