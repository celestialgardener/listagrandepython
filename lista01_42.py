#Calcule e mostre a série 1 + 2/3 + 3/5 + ... + 50/99
u:int=2
d:int=3
soma:int=0
conta:int=0
total:int=0
i:int=0

while u <=50 and d <= 99:
    conta=(u/d) #anotar isso pq deu certo
    print(conta)
    u +=1
    d +=2
    soma += conta
total = soma +1
print(total)
