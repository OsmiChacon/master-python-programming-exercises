# Your code here
def net_amount(registro):
    # Inicializamos el saldo en 0
    saldo = 0
    
    # Convertimos el string en una lista de palabras
    # "D 300 W 200" -> ["D", "300", "W", "200"]
    partes = registro.split()
    
    # Recorremos la lista de 2 en 2 para obtener el par (acción, monto)
    for i in range(0, len(partes), 2):
        accion = partes[i]
        monto = int(partes[i+1])
        
        # Si es Depósito sumamos, si es Retiro (Withdrawal) restamos
        if accion == "D":
            saldo += monto
        elif accion == "W":
            saldo -= monto
            
    return saldo
print(net_amount("D 300 D 300 W 200 D 100"))