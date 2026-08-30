# Prefiero esta porque  la funcion no depende de nada externo,
# recibe "saldo" por parametro y devuelve el resultado con return.
saldo = 500
def retirar(saldo, monto):
    return saldo - monto
saldo = retirar(saldo, 100)
print(saldo)