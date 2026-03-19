QUANT_NUMEROS = 4

numeros: list[float] = [] 
for i in range(QUANT_NUMEROS):
    numero: float = float(input(f"Digite o {i + 1}º número: "))
    numeros.append(numero)
    
print(f"O menor número é {min(numeros)} e o maior é {max(numeros)}")