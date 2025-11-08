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

#solicitar como entrada dois numeros e depois vamos realizar uma operação simples entre eles (soma, subtração, multiplicação ou divisão) com base na escolha do usuario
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