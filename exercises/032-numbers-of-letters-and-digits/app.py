# Your code here
def letters_and_digits(oracion):
    letters = 0
    digits = 0

    for caracter in oracion:
        if caracter.isalpha():
            letters += 1
        elif caracter.isdigit():
            digits += 1
    
    # El test espera exactamente este formato en una sola línea
    return f"LETTERS {letters} DIGITS {digits}"
