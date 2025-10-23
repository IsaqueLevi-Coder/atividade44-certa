# Tabuada Automática
# Peça um número e exiba a tabuada de 1 a 10 usando for.
multi = int(input("Insira o número que será multiplicado: "))

for i in range(1,11):
    print(f"{multi} x {i} = {multi*i}")