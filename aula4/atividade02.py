valor = float(input('Informe o valor: '))
formadepg = input('Forma de pagamento: ').lower()

if valor >250 and formadepg == 'à vista'
    valornovo = valor - valor * 16 / 100
    print(f'O total a pagar : {valornovo}')
else:
    print(f'Sem desconto. Valor a pagar : {valor}')

    
    