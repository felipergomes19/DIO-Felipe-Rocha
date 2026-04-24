mae = {"nome":"Zelia", "idade":"55", "altura":"1,65"}
print(mae["idade"])

contatos ={
    "Zelia":{"email":"zelia@gmail.com","numero":"4551-4125"},
    "Gabriel":{"email":"gabriel@gmail.com","numero":"4551-4238"},
    "B":{"1":"B"}
}


for chave in contatos:
    print(chave,contatos[chave])

#Get serve para verificar se existe uma chave ou não, se existe passa os valores dela
print(contatos.get("chave","Não existe essa chave"))

#O keys informa todas as chaves presentes no dicionário
print(contatos.keys())

#Pop elimina a chave e os elementos dela 
resultado = contatos.pop("Gabriel")
print(resultado)

#Popitem elimina indo do ultimo pro primeiro valor
resultado2 = contatos.popitem()
print(resultado2)

#Adiciona uma nova chave, junto com um valor padrão se quiser
contatos.setdefault("Idade",28)
print(contatos)

#Update atualiza os valores informados
contatos.update({"Zelia": {"Idade": "55"}})
print(contatos)

#Del é uma forma mais simples de deletar itens do dicionário
del contatos["B"]