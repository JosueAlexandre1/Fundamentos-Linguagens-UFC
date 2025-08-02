# 13-scripts-web
# Script de Análise de Vendas CSV em Python
Este material apresenta um script simples em Python, uma linguagem amplamente utilizada para automação e manipulação de dados. O objetivo é demonstrar como o Python pode ser usado para processar um arquivo de dados em formato CSV e gerar um relatório de vendas de forma automatizada.

---

## 🎯 Objetivo
Automação de Tarefas: Criar um script para ler e processar dados de um arquivo CSV, uma tarefa comum em análise de dados.

Manipulação de Dados: Utilizar estruturas de dados do Python (como defaultdict) para agregar e somar informações de maneira eficiente.

Geração de Relatórios: Gerar uma saída formatada e clara com o total de vendas por produto, a partir do processamento dos dados.

---

## ⚙️ Funcionalidades do Script
## 🔹 Módulos Utilizados
csv: Módulo padrão do Python para ler e escrever arquivos CSV de forma estruturada.

collections.defaultdict: Uma subclasse de dicionário que fornece um valor padrão para chaves que ainda não existem, simplificando a contagem e a soma dos totais.

## 🔸 Lógica do Programa
A função gerar_relatorio recebe o nome de um arquivo CSV como entrada.

O arquivo é aberto no modo de leitura, e a função csv.DictReader é usada para tratar cada linha como um dicionário, onde as chaves são os cabeçalhos das colunas.

O script itera sobre cada linha do arquivo.

Para cada linha, ele verifica se a venda foi concluída ('Vendido' == 'Sim').

Se a venda for válida, a quantidade é somada ao total do produto correspondente no dicionário totais.

Ao final, o script imprime um relatório formatado com o total de unidades vendidas de cada produto.

---

## 📎 Arquivos inclusos
`relatorio_vendas.py`: O script em Python para processar o arquivo CSV.

`vendas.csv`: O arquivo de dados em formato CSV, que serve como entrada para o script.

---

## 📘 Disciplina
Fundamentos de Linguagens de Programação – Universidade Federal do Ceará (UFC)