valor = int(input("Digite um número: "))

if valor > 0 and valor % 2 == 0:
    print("O número {} é positivo e par.".format(valor))
elif valor > 0 and valor % 2 == 1:
    print("O número {} é positivo e ímpar.".format(valor))
elif valor < 0 and valor % 2 == 0:
    print("O número {} é negativo e par.".format(valor))
elif valor < 0 and valor % 2 == 1:
    print("O número {} é negativo e ímpar.".format(valor))
else:
    print("Zero não é positivo nem negativo.")
