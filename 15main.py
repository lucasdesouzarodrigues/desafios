despesas = {'aluguel', 'alimentacao', 'transporte'}
despesas.add('saude')
despesas.add('lazer')

despesas_lista = list(despesas)
i = 0
while i < len(despesas_lista):
    print(despesas_lista[i])
    i += 1