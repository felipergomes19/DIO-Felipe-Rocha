idades = [20,22,17,16,15,16,17]
linguas = ["Espanhol","Alemao","Ingles","Frances","Russo","BR"]

#Ordem crescente ou alfabética
idades.sort()
print(idades)

#Ordem decrescente, contrário da alfabetica
idades.sort(reverse=True)
print(idades)

"""
    Lambda:funcão anonima
    Len:Pega a quantidade de caracteres em uma string e transforma em um número inteiro
"""
linguas.sort(key=lambda x: len(x))
print(linguas)

linguas.sort(key = lambda x: len(x), reverse=True)
print(linguas)