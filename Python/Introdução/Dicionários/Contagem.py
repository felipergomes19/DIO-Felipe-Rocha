# Lê a linha de entrada e separa os produtos em uma lista
produtos = input().strip().split()

mais_frequente = None
maior_contagem = -1

contagem = {}

for produto in produtos:
    if produto in contagem:
        contagem[produto] += 1
    else:
        contagem[produto] = 1

mais_frequente = None
maior_contagem = -1

for produto in produtos:
    if contagem[produto] > maior_contagem:
        maior_contagem = contagem[produto]
        mais_frequente = produto

print(mais_frequente)