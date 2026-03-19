QUANT_NOMES: int = 3

nomes: list[str] = []
for i in range(QUANT_NOMES):
    nome: str = input(f"Digite o {i + 1}º nome: ")
    nomes.append(nome)
    
nomes.sort()
print(f"\nOs nomes em ordem alfabética: {nomes}")