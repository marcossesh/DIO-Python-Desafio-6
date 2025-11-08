#Receber dois dados diferentes do usuario e concatenar os dois dados em uma unica string
dados1 = input("Digite o primeiro dado: ")
dados2 = input("Digite o segundo dado: ")
dados_concatenados = dados1 + " " + dados2
print("Dados concatenados:", dados_concatenados)

#Solicitar uma string e um numero inteiro, repetir a string o numero de vezes indicado pelo usuario
string_usuario = input("Digite uma string: ")
numero_repeticoes = int(input("Digite um numero inteiro: "))
string_repetida = string_usuario * numero_repeticoes
print("String repetida:", string_repetida)

#solicitar como entrada dois numeros e depois vamos realizar uma operação simples entre eles (soma, subtracao, multiplicacao ou divisao) com base na escolha do usuario
num1 = float(input("Digite o primeiro numero: "))
num2 = float(input("Digite o segundo numero: "))
operacao = input("Escolha a operacao (soma, subtracao, multiplicacao, divisao): ").lower()
if operacao == "soma":
    resultado = num1 + num2
elif operacao == "subtracao":
    resultado = num1 - num2
elif operacao == "multiplicacao":
    resultado = num1 * num2
elif operacao == "divisao":
    if num2 != 0:
        resultado = num1 / num2
    else:
        resultado = "Erro: Divisao por zero nao e permitida."
else:
    resultado = "Operacao invalida."

print("Resultado:", resultado)

#Como entrada, receba um número inteiro e verifique se ele é par ou ímpar. Uma dica é: Utilize condicionais para realizar a verificação e, se possível, 
# faça uso do Github Copilot(ou outra IA) para otimizar a estrutura do código.

numero = int(input("Digite um numero inteiro: "))
if numero % 2 == 0:
    print("O numero e par.")
else:
    print("O numero e impar.")

#Descrição: Agora vamos calcular a média de três notas fornecidas na entrada do usuário. 
# Uma dica é: Utilize operadores aritméticos para realizar o cálculo da média.

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
media = (nota1 + nota2 + nota3) / 3
print("A média das notas é:", media)

#Vamos testar se uma palavra é um palíndromo?! Uma dica é: Utilize conceitos de manipulação de strings para inverter a palavra e comparar com a original.
palavra = input("Digite uma palavra: ")
if palavra == palavra[::-1]:
    print("A palavra é um palíndromo.")
else:
    print("A palavra não é um palíndromo.")

