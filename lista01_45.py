#Calcule e mostre a série 1 – 2/4 + 3/9 – 4/16 + 5/25 - ... + 15/225
#meu Deus
n:int=1
i:int=0
sum:int=0
num:int=0
#15**2 = 255, pega o quadrado do segundo numero e se fir par soma com o proximo senao nao some
while n <= 15:
    sum = n / (n**2)
    if n %2 == 0:
        num -= sum
    else:
        num += sum
    n+=1
print(num)

