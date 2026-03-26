#39. Calcule a quantidade de grãos contidos em um tabuleiro de xadrez onde:
#Casa: 1 2 3 4 ... 64
#Qdte: 1 2 4 8 ... N

qtd:int=0
casa:int=1
qtdp:int= 1
print(qtdp)
while casa <= 64 :
    qtd = (qtdp *2)
    casa +=1
    print(qtd)
    qtdp = qtd
    