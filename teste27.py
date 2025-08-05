import random
n1=str(input('Digite aluno: '))
n2=str(input('Digite aluno: '))
n3=str(input('Digite aluno: '))
n4=str(input('Digite aluno: '))
lista= [n1,n2,n3,n4]
escolhido = random.choice(lista)
print('O {} eh o escolhido'.format(escolhido))