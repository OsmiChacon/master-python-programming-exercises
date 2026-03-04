# Your code here
def number_of_uppercase(frase):
    counts = {"UPPERCASE": 0, "LOWERCASE": 0}
    
    for caracter in frase:
        if caracter.isupper():
            counts["UPPERCASE"] += 1

        elif caracter.islower():
            counts["LOWERCASE"] += 1
            
    return f"UPPERCASE {counts['UPPERCASE']} LOWERCASE {counts['LOWERCASE']}"

print(number_of_uppercase("Hello world!"))