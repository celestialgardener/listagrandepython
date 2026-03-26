#Receba 100 números inteiros reais. Verifique e mostre o maior e o menor valor. Obs.:
#somente valores positivos.
i:int=0
c:int=0
maior:int=0
menor:int=0
a:int=0
b:int=0
numero:int=0
numero = int(input("digite um numero "))
maior = numero
menor = numero
c = 1
if numero <=0:
    print("valor errado tem que ser positivo.")



while c < 100:
    numero = int(input("digite numeros"))
    if numero >= 0:
        if numero > maior:
            maior = numero
        if numero < menor:
            menor = numero
        c += 1
    else:
        print("apenas numeros positivos")

print("maior", maior)
print("menor", menor)