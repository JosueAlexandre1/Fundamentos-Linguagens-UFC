# 07-implementacao-subprogramas
# Pilha de Chamadas de Função Recursiva
Este material apresenta um exemplo de subprograma recursivo e a visualização de sua pilha de chamadas. A função utilizada calcula o fatorial de um número inteiro, demonstrando como a recursão funciona e como o compilador gerencia as chamadas de função na memória.

---
## 🎯 Objetivo
Compreender a Recursão: O principal objetivo é explicar como uma função pode chamar a si mesma para resolver um problema, dividindo-o em subproblemas menores e mais simples.

Visualizar a Pilha de Chamadas: Ilustrar o funcionamento da pilha de execução (call stack), mostrando a sequência de chamadas e retornos até que a condição de parada (caso-base) seja alcançada.

---

## ⚙️ Exemplo Implementado: Cálculo de Fatorial
## 🔹 Estrutura do Código
A função fatorial(n) é definida com um caso-base (if (n == 0)) que retorna 1, evitando um loop infinito.

O passo recursivo (else) retorna o produto de n pelo fatorial do número anterior (n - 1), criando uma sequência de chamadas aninhadas.

## 🔸 Pilha de Chamadas
A pilha de chamadas para o cálculo de fatorial(4) é descrita abaixo, representando a ordem em que as funções são chamadas e o resultado é propagado de volta:

main chama fatorial(4)
│
├── fatorial(4)
│   └── fatorial(3)
│       └── fatorial(2)
│           └── fatorial(1)
│               └── fatorial(0) → retorna 1
│               ← retorna 1 * 1 = 1
│           ← retorna 2 * 1 = 2
│       ← retorna 3 * 2 = 6
│   ← retorna 4 * 6 = 24
Fase de Empilhamento: Cada chamada de fatorial() é empilhada, com cada nova chamada esperando a anterior retornar seu valor.

Fase de Desempilhamento: Quando o fatorial(0) retorna 1 (o caso-base), a pilha começa a ser desempilhada. Os valores de retorno são multiplicados sequencialmente até que a chamada original, fatorial(4), complete sua execução e retorne o resultado final para a função main.

---

## 📎 Arquivos inclusos
`fatorial_recursivo.c`: Código-fonte em C que implementa a função fatorial recursiva e a chama na função principal.

## 📘 Disciplina
Fundamentos de Linguagens de Programação – Universidade Federal do Ceará (UFC)