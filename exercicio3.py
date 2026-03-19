QUANT_NOTAS: int = 4

todas_notas: list[float] = []

for i in range(QUANT_NOTAS):
    nota: float = float(input(f"Digite a {i + 1}º nota: "))
    
    if <= 0 nota <= 10:
        todas_notas.append(nota)
    else:
        break

if len(todas_notas):
    print(f"\nA média é: {sum(todas_notas) / len(todas_notas)}")
else:
    print("\nNenhuma nota válida")
