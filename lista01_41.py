#Mostre todas as possibilidades de 2 dados de forma que a soma tenha como resultado 7.
pos:int=0
res:int=0
d1:int=1
d2:int=6
i:int=1
#6+1
#5+2
#4+3
#3+4
#2+5
#1+6
while i <=6 and d1<7:
    if (d1 + d2) ==7:
      print(d1,d2)
      d1+=1
      d2-=1
      i =+ 1

    
