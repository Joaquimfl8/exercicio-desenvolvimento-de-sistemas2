QUANT_NUMEROS: int = 6

numeros_pares: list[int] = []

for i in range(QUANT_LETRAS):
    current: int = int(input(f"Digite o {i + 1}º número: "))

    if not (current % 2):
        numeros_pares.append(current)

if len(numeros_pares):
    print(f"\nOs números pares são {numeros_pares}")
else:
    print(f"\nNenhum número par")
