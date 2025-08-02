def filtrar(lista, func):
    if not lista:
        return []
    if func(lista[0]):
        return [lista[0]] + filtrar(lista[1:], func)
    else:
        return filtrar(lista[1:], func)

def somar(lista):
    if not lista:
        return 0
    return lista[0] + somar(lista[1:])

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

pares = filtrar(numeros, lambda x: x % 2 == 0)
resultado = somar(pares)

print("Números pares:", pares)
print("Soma dos pares:", resultado)
