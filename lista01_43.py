#Calcule e mostre quantos anos serão necessários para que Ana seja maior que Maria
#sabendo que Ana tem 1,10 m e cresce 3 cm ao ano e Maria tem 1,5 m e cresce 2 cm ao ano.
ma:int=150
aa:int=110
i:int=0

while aa<ma:
    i+=1
    aa = (aa ) + (3)
    ma = (ma ) + (2)
print('vai demorar ',i," anos")
