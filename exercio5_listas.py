import randon
sortar=[]
while True:
    print("Digite FIM quando terminar a lista")
    nome=input("digite o nome para ser sorteado")
    sortar.append(nome)
    if nome=="FIM":
        break

randon.shuffle(sortar)

ganhador=randon.shoice(sortar)

print(ganhador)
print("PARABÉNS!!!!!")
 
    