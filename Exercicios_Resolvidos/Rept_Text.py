# Agora vamos solicitar uma string e um número inteiro como entrada. Depois teremos que retornar a string repetida o número de vezes informado. 

infor = input("Digite a string: ").strip()
num = int(input("Digite o número: "))

infor_repetida = (infor + " ") * num
print(infor_repetida)

