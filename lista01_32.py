#Receba um número inteiro. Calcule e mostre o seu fatorial.
f:int= 1
i:int= 0
n:int=0



n = int(input("coloque o numero"))
f= 1
i= n

while i > 0:
    f *= i   
    i -= 1  

#se o stackoverflow esta certo isso *= significa que uma variavel é um certo valor ate depois de uma operaçção, nesse caso f =4 antes de ser 4x3

print(f)
