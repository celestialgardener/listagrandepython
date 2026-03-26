#Receba um número. Calcule e mostre a série 1 + 1/2 + 1/3 + ... + 1/N.
n:int=0
i:int=1
sum:int=0
num:int=0
total:int=0
n = int(input('me diga o numero'))
while i <= n-1:
    i+=1
    sum = 1 / i
    num += sum
total = 1 + num
print(total)






    