#Receba um número inteiro. Calcule e mostre a série de Fibonacci até o seu N’nésimo termo.

atual:int=0
antes:int=0
pro:int=0
a:int=0
b:int=0
n:int=0
i:int=0

n=int(input('quantas vezes'))
if n < 2:
    print('0')
else:
    print('0')
    print('1')
    antes =0
    atual= 1
    while i <= n-3:
        pro=(antes+atual)
        print(pro)
        antes=atual
        atual=pro
        i+=1