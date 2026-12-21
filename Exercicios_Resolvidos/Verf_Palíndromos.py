# Vamos testar se uma palavra é um palíndromo?! Uma dica é: Utilize conceitos de manipulação de strings para inverter a palavra e comparar com a original.

print('Vamos verificar se sua palavra é um palíndromo!')
palavra = input('Digite sua palavra:').strip()
palavra_invert = palavra[::-1]

if palavra == palavra_invert:
    print(f'A palavra {palavra} é um palíndromo!')
else: 
    print(f'A palavra {palavra} não é um palíndromo!')