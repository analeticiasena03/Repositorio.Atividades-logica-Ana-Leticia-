def lista_pares():
    lista=[1, 2, 3,99,88,87,67,98,97,5]
    lista_pares_numeros=[]
    for numero in lista:
        if numero%2==0:
            lista_pares_numeros.append(numero)
        
        print(lista_pares_numeros)