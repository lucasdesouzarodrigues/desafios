clientes_online = {"Maria", "João", "Ana", "Carlos"}
clientes_fisicos = {"Ana", "Carlos", "Pedro", "João"}
clientes_comuns = clientes_online.intersection(clientes_fisicos)
print(clientes_comuns)
# {'Ana', 'Carlos', 'João'}
