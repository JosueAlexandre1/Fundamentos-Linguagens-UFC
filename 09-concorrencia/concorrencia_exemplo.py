import threading
import time

saldo = 1000

def sacar(valor):
    global saldo
    print("Iniciando saque...")
    time.sleep(2)
    if saldo >= valor:
        saldo -= valor
        print(f"Saque de R${valor} realizado. Saldo restante: R${saldo}")
    else:
        print("Saldo insuficiente.")
        
def consultar_saldo():
    print("Consultando saldo...")
    time.sleep(1)
    print(f"Saldo atual: R${saldo}")

t1 = threading.Thread(target=sacar, args=(500,))
t2 = threading.Thread(target=consultar_saldo)

t1.start()
t2.start()

t1.join()
t2.join()
