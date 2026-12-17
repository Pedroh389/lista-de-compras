# lista de compras
itens = []
precos = []

qtd = int(input("Quantos itens voce vai comprar? "))

for i in range(qtd):
    nome = input("Nome do item: ")
    preco = float(input("Preco do item: "))
    itens.append(nome)
    precos.append(preco)

total = 0
for p in precos:
    total += p

print("Sua lista:")
for i in range(qtd):
    print(itens[i], "- R$", precos[i])

print("Total: R$", total)

maior = precos[0]
nome_maior = itens[0]
for i in range(qtd):
    if precos[i] > maior:
        maior = precos[i]
        nome_maior = itens[i]

print("Item mais caro:", nome_maior, "- R$", maior)