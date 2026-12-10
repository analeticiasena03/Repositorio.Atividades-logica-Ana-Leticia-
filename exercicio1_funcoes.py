def calcula_area_circulo():
    diametro=int(input("digite o diametro do circulo"))
    pi=3.14
    print(diametro*pi)
def calcula_area_triangulo():
    base_t=int(input("digite o valor da base"))
    altura_t=int(input("digite o valor da altura"))
    print((base_t*altura_t)/2 )
def calcule_area_retangulo():
    base=int(input("digite o valor da base"))
    altura=int(input("digite o valor da altura"))
    print(base*altura)


print("*"*30)
print("CALCULOS DAS FIGURAS GEOMETRICAS")
print("*"*30)
print("1.Circulo")
print("*"*30)
print("2.Triâmgulo")
print("*"*30)
print("3.Retângulo")
print("*"*30)
print("Qual figura deseja calcular a área?")

area_que_deseja_calcular=int(input("digite o número que representa a figura que deseja calcular "))
if area_que_deseja_calcular==1:
    calcula_area_circulo()
    
if area_que_deseja_calcular==2:
    calcula_area_triangulo()

else:
    calcule_area_retangulo()
