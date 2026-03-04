
# Your code here
class InputOutString:
    def __init__(self):
        self.s = ""

    def get_string(self):
        self.s = input("Escribe algo: ")

    def print_string(self):
        print(self.s.upper())

# --- PRUEBA DE LA CLASE ---

# 1. Creamos un objeto (una instancia) de nuestra clase
objeto = InputOutString()

# 2. Llamamos al método para capturar el texto
objeto.get_string()

# 3. Llamamos al método para mostrarlo en mayúsculas
objeto.print_string()