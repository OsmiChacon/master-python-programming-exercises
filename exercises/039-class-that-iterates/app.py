# Your code here
class DivisibleBySeven:
    
    def iterator(self, n):
        
        for i in range(0, n + 1):
            
            if i % 7 == 0:
              
                yield i

# --- PRUEBA ---
if __name__ == "__main__":
    prueba = DivisibleBySeven()
    for n in prueba.iterator(50):
        print(f"Encontrado: {n}")