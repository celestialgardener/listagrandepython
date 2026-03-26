#Receba um número N. Calcule e mostre a série 1 + 1/1! + 1/2! + ... + 1/N!
n:int=0
i:int=1
sum:int=0
num:int=0
total:int=0
fi:int=0
f:int=0
n = int(input('me diga o numero'))
fi=i+1
while i <= n-1:
    i+=1
    while fi > 0:
        fi *= i   
        i -= 1  
    sum = 1 / fi
    num += sum
total = 1 + num
print(total)