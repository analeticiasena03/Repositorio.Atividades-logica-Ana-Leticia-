# # #questao 1
# frutas=[]
# frutas.append("Morango")
# frutas.append("Banana")
# frutas.append("uva")
# frutas.append("Laranja")
# frutas.append("maçã")

# print(frutas)

# # #questao 2
# numeros=[10,20,30,40,50]
# numeros.sort(reverse=True)
# print(numeros)

# # #questao 3
# alunos=["Eloi","Pedro","Pietra"]
# alunos.append("Heloa")
# alunos.append("Davi")
# print(alunos)

#  #questao 4
# linguagems=["Python","Java","CTT","PHP"]
# linguagems.insert(2,"JavaScript")
# print(linguagems)

# # #questao 5
# numeros16=[1,2,3,4,5.6]
# print(numeros16)

# numeros16.pop(5)
# print(numeros16)

# # #questao 6
# cores=["Azul","Verde","Vermelho","verde","Amarelo"]
# cores.remove("verde")
# print(cores)

# # #quetao 7
#animais=["Vaca","Cachorro","Gato","Pato","Raposa"]
#del animais[3]
#print(animais)

#queatao 8
sorteio=[]
while True:
    resposta=int(input("Deseja adicionar seu nome ao nosso sorteio?"
    "Digite 1 para sim e 2 para não "))
    if resposta==1:
        pessoa=input("digite seu nome aqui ")
        sorteio.append(pessoa)

    else:
        break
sorteio.sort
print(sorteio)

import random
random.shuffle(sorteio)
random.choice(sorteio)
print(sorteio)
