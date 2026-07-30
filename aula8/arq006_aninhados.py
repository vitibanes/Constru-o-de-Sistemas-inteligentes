valor = int(input("Digite um número: "))

if valor > 0:
    print("O número {} é positivo.".format(valor))
    if valor % 3 == 0:
        print("O número {} é divisível por 3.".format(valor))
    elif valor % 5 == 0:
        print("O número {} é divisível por 5.".format(valor))
    else:
        print("O número {} não é divisível por 3 nem por 5.".format(valor))
elif valor < 0:
    print("O número {} é negativo.".format(valor))
    if abs(valor) % 7 == 0:
        print("O número {} é divisível por 7.".format(valor))
    else:
        print("O número {} não é divisível por 7.".format(valor))
else:
    print("O número é zero.")
