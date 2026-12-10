dicionario= {
    'nome': 
    'idade':
    'cpf':
    }
while True:
    nome=input("digite seu nome")
    idade=int(input("digite sua idade"))
    cpf=input("digite seu cpf")

    dicionario["nome"].append(nome)
    dicionario["idade"].append(idade)
    dicionario["cpf"].apend(cpf)

    ir=input("deseja continuar? 1(sim)/2(não)")
    if ir==2:
        break


