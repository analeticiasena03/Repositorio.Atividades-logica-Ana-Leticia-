lista=[int(input("digite 10 números. de um espaço a cada númeno"))]

impares=0
pares=0

for numero in lista:
    if numero%2==0:
        pares+1=pares
    else:
        impares+1=impares
print( "números impares:")
print(impares)

print("números pares:")
print(pares)