TASA_CAMBIO = 36.6

def a_dolares(cordobas):
    dolares = cordobas / TASA_CAMBIO   # 'dolares' nace aqui, es local
    return dolares

print(a_dolares(366))
print(dolares)

