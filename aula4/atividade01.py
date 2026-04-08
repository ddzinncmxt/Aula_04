valor = float(input('Insira o valor: '))
desconto = valor * 16 / 100
valorfinal = valor - desconto
if valor >250:
    print(f'valor com desconto: {valorfinal}')
elif valor <250:
    print(f'Valor: {valor}')
