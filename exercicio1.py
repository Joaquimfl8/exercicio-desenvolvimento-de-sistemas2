VOGAIS = ["a", "e", "i", "o", "u"]

palavra: str = input("Digite uma palavra: ")
vogais_da_palavra = []

for letra in palavra:
    if letra in VOGAIS:
       vogais_da_palavra.append(letra)
       
print(f"A palavra {palavra} tem {len(vogais_da_palavra)} vogais")