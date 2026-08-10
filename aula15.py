# diferença de lista e arrays
# listas são mais flexíveis, podem conter diferentes tipos de dados
# arrays são mais eficientes para operações matemáticas e científicas, mas geralmente contêm apenas um tipo de dado.
# lista usa mais memória, mas é mais fácil de usar e manipular. Arrays são mais rápidos e eficientes, mas podem ser mais difíceis de trabalhar.

# a lista guarda ponteiros (endereços) apontados para objetos espalhados na memória, enquanto o array guarda os dados em blocos contíguos de memória.

# quando usar um ou outro?

# se você precisa de flexibilidade e facilidade de uso, escolha uma lista.
# se você precisa de desempenho e eficiência, escolha um array.

import array 

# 'i' faz com que o array seja de inteiros (int)
vetor_inteiros = array.array('i', [10, 20, 30, 40])

print("Array de inteiros: ", vetor_inteiros)
print("O valor presente no índice 0 é: ", vetor_inteiros[0])

# tentando inserir um valor de tipo diferente no array
try:
    vetor_inteiros.append('AB')
except TypeError as e:
    print("\nErro de tipagem: O Array bloqueou a inserção!")
    print("Motivo: ", e)

idade = [17, 25, 43, 50]

for i in range(len(idade)):
    idade[i] += 1
print("\nIdades atualizadas: ", idade)

import numpy as np

precos = np.array([100.0, 250.0, 400.0, 150.0])

precos_com_desconto = precos * 0.9

# print("\nPreços com desconto: ", precos_com_desconto)

# print('\n\nRelatorio financeiro para mercado')
# print('Soma total dos novos preços: ', precos_com_desconto.sum())
# print('Preço médio dos novos preços: ', precos_com_desconto.mean())
# print('Preço máximo dos novos preços: ', precos_com_desconto.max())
# print('Preço mínimo dos novos preços: ', precos_com_desconto.min())

# mascara booleana para filtrar preços acima de 100
precos_acima_100 = precos[precos > 100]
print("\nPreços acima de 100: ", precos_acima_100)

# crie um vetor com numpy com os valores de 1 a 10
# faça a media dos valores do vetor
# retorne apenas os pares

numeros = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
media = np.mean(numeros)
pares = numeros[numeros % 2 == 0]
print("\nNúmeros pares: ", pares)
print("Média dos números: ", media)
