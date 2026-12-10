agenda={
    'CPF':[],
    'Nome':[],
    'Idade':[],
    'Telefone':[]
    }

while True:
    cpf=input("digite seu cpf")
    nome=input("digite seu nome")
    idade=int(input("digite sua idade"))
    telefone=input("digite se telefone para contato")

    agenda["CPF"].append(cpf)
    agenda["Nome"].append(nome)
    agenda["Idade"].append(idade)
    agenda["Telefone"].append(telefone)

    continuar=input("deseja continuar? 1(sim) 2(não)")
    if continuar=="2":
        break


    print(agenda)
