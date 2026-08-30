saldo = 500
def retirar(monto):
    global saldo
    saldo = saldo - monto
    return saldo

print(retirar(100))