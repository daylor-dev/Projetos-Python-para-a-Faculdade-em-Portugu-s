#ALGORITMO 1: Faça um algoritmo para calcular a média aritmética
#entre duas notas de um aluno e mostrar sua situação,
#sendo este aluno aprovado ou reprovado.

#Passo 1: receber duas notas no def
#Passo 2: estabelecer a váriavel média
#Passo 3: Decidir se o aluno foi aprovado ou não com base na seguinte lógica: 
# se a váriavel média for > 6, aprovado. Qualquer outra opção: reprovado
# Passo 4:  retornar as soma das notas dividas por 2 


def media(x, y): 
    media = (x + y)/2

    if media >= 6:
        return f"A média do aluno foi de {media}. Aprovado"
    else:
        return f"A média foi {media}. Reprovado"


teste_1 = media(3,4)

print(teste_1)

#ALGORITMO 4 - Faça um algoritmo para calcular o novo salário de um
#funcionário. Sabe-se que os funcionários que possuem salário atual até R$
#500,00 terão aumento de 20%; os demais terão aumento de 10%.

#Passo 1: Perguntar o salário atual com input

#Passo 2: se o salário atual for 500, adicionar 20% de 500 ao salário

#Passo 3: Se o salário atual for outro, adicionar 10%

salario_atual = int(input("Digite o salário atual: "))


if salario_atual == 500:
    novo_salario = salario_atual + 500*20/100
    a = "20%"
    
else: 
    a = "10%"
    novo_salario = salario_atual + 500*10/100

print(f"O novo salário é {novo_salario} com aumento de {a}")