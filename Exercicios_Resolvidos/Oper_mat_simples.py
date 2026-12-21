# Vamos solicitar como entrada dois números e depois vamos realizar uma operação simples entre eles.

num1 = float(input('Digite o primeiro número:'))
num2 = float(input('Digite o segundo número:'))

operacao = input('Qual operação deseja realizar? (+, -, *, /):').strip()

if operacao == '+':
    print(num1 + num2)
elif operacao == '-':
    print(num1 - num2)
elif operacao == '*':
    print(num1 * num2)
elif operacao == '/': 
    print(num1 / num2)
else: 
    print('Operação inválida!')


    


