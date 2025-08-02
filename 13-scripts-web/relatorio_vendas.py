import csv
from collections import defaultdict

# Arquivo CSV de exemplo: vendas.csv
# Produto,Quantidade,Vendido
# Caneta,10,Sim
# Lápis,5,Não
# Caneta,7,Sim
# Borracha,3,Sim

def gerar_relatorio(nome_arquivo):
    totais = defaultdict(int)
    
    with open(nome_arquivo, newline='') as csvfile:
        leitor = csv.DictReader(csvfile)
        for linha in leitor:
            if linha['Vendido'].lower() == 'sim':
                produto = linha['Produto']
                quantidade = int(linha['Quantidade'])
                totais[produto] += quantidade
                
    print("Relatório de vendas concluídas:")
    for produto, total in totais.items():
        print(f"{produto}: {total} unidades vendidas")

if __name__ == "__main__":
    gerar_relatorio('vendas.csv')
