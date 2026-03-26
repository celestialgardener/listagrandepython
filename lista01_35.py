#Receba 2 números inteiros, verifique qual o maior entre eles. Calcule e mostre o resultado da
#somatória dos números ímpares entre esses valores.
a:int=0
b:int=0
imp:int=0
i:int=0
resto:int=0
a=int(input('entre o valor 1 '))
b=int(input('entre o valor 2 '))

if a>b:
    i = a #pq o A é maior
    while i >= b:
        
        resto = i
        i-=1
        if resto % 2 !=0:
            imp += resto
    print(imp)        
if b>a:
    i = b
    while i >= a:
        
        resto = i 
        i-=1
        if resto % 2 !=0:
            imp +=resto
    print(imp)