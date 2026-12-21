# Como entrada, receba um número inteiro e verifique se ele é par ou ímpar. Uma dica é: Utilize condicionais para realizar a verificação e, se possível, faça uso do Github Copilot(ou outra IA) para otimizar a estrutura do código.

print('Vamos verificar se seu número é par ou impar?')
num = float(input('Digite um número:'))

if num % 2 == 0:
    print(f'{num} é par!')
else: 
    print(f'{num} é ímpar!')

    