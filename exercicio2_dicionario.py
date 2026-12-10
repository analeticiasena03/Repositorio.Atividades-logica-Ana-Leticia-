dicionario_principal={}
while True:
    for i in range(5):
        informaçao=(input("digite sua informação"))
        dicionario_principal["informaçao"]=informaçao

        dicionario_principal.clear()

    dicionario_beckup=dict(dicionario_principal)
    dinovo=input("deseja repetir a ação? 1(sim) 2(não)")
    if dinovo==2:
        break