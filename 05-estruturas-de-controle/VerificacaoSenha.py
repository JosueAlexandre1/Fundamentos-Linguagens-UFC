senha_correta = "1234"
tentativas = 0
limite = 3

while tentativas < limite:
    entrada = input("Digite a senha (ou 'sair' para desistir): ")

    if entrada == "sair":
        print("Você desistiu do acesso.")
        break

    if entrada == senha_correta:
        print("Acesso permitido!")
        break
    else:
        print("Senha incorreta.")
        tentativas += 1
        continue

if tentativas == limite:
    print("Número de tentativas excedido. Acesso bloqueado.")
