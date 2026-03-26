#Receba um número. Calcule e mostre os resultados da tabuada desse número.
n:int=0
t:int=1
r:int=0
n=int(input('qual numero'))
while  t<=10 :
    r = n*t
    print(n,"X",t,"=",r)
    t+=1