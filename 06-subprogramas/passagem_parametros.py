def dobrar_valor(x):
    x = x * 2
    print("Dentro da função (valor):", x)

def dobrar_lista(lista):
    for i in range(len(lista)):
        lista[i] *= 2
    print("Dentro da função (referência):", lista)

a = 10
b = [10, 20, 30]

dobrar_valor(a)
print("Fora da função (valor):", a)

dobrar_lista(b)
print("Fora da função (referência):", b)
