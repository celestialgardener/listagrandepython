#Receba 2 números inteiros. Verifique e mostre todos os números primos existentes entre
#eles.
a:int=0
b:int=0
primo:int=0
num:int=0
a = int(input('entre o valor 1:' ))
b = int(input('entre o valor 2:' ))
if a > b:
    a, b = b, a
num = a
while num <= b:
    if num >= 2:
        i = 2
        primo = 1

        while i <= num // 2:
            if num % i == 0:
                primo = 0
            i += 1

        if primo ==1:
            print(num)

    num += 1