#Variaveis
idade = int(input('idade: '))
tem_cnh = input('tem CNH (s/n)?')
#condições
if idade >= 18 and tem_cnh == 's':
    print('Pode Dirigir!')
else:
    print('Não pode dirigir.')

    