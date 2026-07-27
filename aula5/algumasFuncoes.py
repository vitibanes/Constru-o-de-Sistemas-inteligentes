# Importando classes e funções do módulo math
import math

# ALGUMAS FUNÇÕES NATIVAS DO PYTHON

# A função divmod() retorna o quociente e o resto da divisão de dois números
quociente, resto = divmod(5, 3)
print(resto)  # Retorna 3

# A função abs() retorna o valor absoluto de um número
print(abs(-11))  # Retorna 11

# A função pow() calcula a potência de um número
print(pow(2, 3))  # Calcula 2 elevado à potência de 3

# A função bin() converte um número inteiro para uma representação binária
print(bin(10))  # Retorna '0b1010'

# A função oct() converte um número inteiro para uma representação octal
print (oct(80))  # Retorna '0o120'

# A função hex() converte um número inteiro para uma representação hexadecimal
print (hex(255))  # Retorna '0xff'

# A função round() arredonda um número para o inteiro mais próximo ou para um número específico de casas decimais
print(round(3.1415, 2))  # Arredonda o número para 2 casas decimais

# A função math.ceil() arredonda um número para cima, retornando o menor inteiro maior ou igual ao número fornecido
print(math.ceil(3.2))  # Retorna 4

# A função math.floor() arredonda um número para baixo, retornando o maior inteiro menor ou igual ao número fornecido
print(math.floor(3.8))  # Retorna 3

# A função math.fabs() retorna o valor absoluto de um número em ponto flutuante
print(math.fabs(-5.7))  # Retorna 5.7

# A função math.factorial() retorna o fatorial de um número inteiro não negativo
print(math.factorial(5))  # Retorna o fatorial de 5, que é 120

# A função math.fmod() retorna o resto da divisão de dois números em ponto flutuante
print(math.fmod(10, 3))  # Retorna o resto da divisão de 10 por 3, que é 1
 
# A função math.trunc() retorna a parte inteira de um número em ponto flutuante, descartando a parte decimal
print(math.trunc(3.9))  # Retorna a parte inteira de um número em ponto flutuante, descartando a parte decimal

# A função math.pow() calcula a potência de um número
print(math.pow(2, 3))  # Calcula 2 elevado à potência de 3, retornando 8.0

# A função math.sqrt() calcula a raiz quadrada de um número
print(math.sqrt(16))  # Calcula a raiz quadrada de um número, retornando 4.0

# A função math.pi() retorna o valor de π
print(math.pi)  # Retorna o valor de π, que é aproximadamente 3.141592653589793

# A função math.e() retorna o valor de e
print(math.e)  # Retorna o valor de e, que é aproximadamente 2.718281828459045

# Euler elevado à potência de 2 é aproximadamente 7.38905609893065
print(math.exp(2)) 

# A função math.log() calcula o logaritmo natural (base e) de um número
print(math.log(1000, 10))  # Calcula o logaritmo de 1000 na base 10, retornando 3.0

# A função .strip() remove os espaços em branco do início e do final de uma string
print("           espaço             ".strip())

# A função .replace() substitui uma substring por outra em uma string
texto = "Python é uma linguagem de programação"
print(texto.replace("Python", "Java"))  # Substitui a palavra "Python" por "Java" na string



# help()  # Exibe a documentação de uma função ou objeto

print()  # Imprime uma mensagem no console
input()  # Lê uma entrada do usuário
len()  # Retorna o comprimento de um objeto
pow()  # Calcula a potência de um número
str()  # Converte um valor para string
int()  # Converte um valor para inteiro
float()  # Converte um valor para ponto flutuante
bool()  # Converte um valor para booleano
list()  # Cria uma lista
tuple()  # Cria uma tupla
dict()  # Cria um dicionário
set()  # Cria um conjunto


