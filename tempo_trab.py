import os
os.system("cls")

# ENTRADA DE DADOS

matricula = (input('Digite sua matricula:'))

ano_nascimento = (int(input('Digite seu ano de nascimento:')))

tempo_trabalho = (int(input('Digite seu tempo de trabalho:')))

# PROCESSAMENTO

ano = 2026

if ano >= 65 or tempo_trabalho >= 30:
    resultado ='Você pode se aposentar!'

else: 
    print('Você não pode se aposentar')

#SAIDA
print('\n- Resultado -')
print(f'Ano: {ano}')
print(f'Tempo: {tempo_trabalho}')
print(f'Resultado: {resultado}')