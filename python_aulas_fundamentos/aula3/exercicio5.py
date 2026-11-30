nome = input ( 'Digite o nome: ')
idade = int ( input ('Digite a idade: '))
defi = input ( 'Pessoa com deficiência? (sim ou nao) ')
gest = input ( 'Pessoa gestante? (sim ou nao) ')

if idade >= 65 or defi == 'sim' or gest == 'sim':
    print ('Fila preferêncial ' )
else:
    print ( 'Fila normal' )