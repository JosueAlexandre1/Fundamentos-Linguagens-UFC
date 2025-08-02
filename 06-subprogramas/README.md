# 06-subprogramas
# Passagem de Parâmetros por Valor e Referência
Este material apresenta a implementação de funções que demonstram a diferença entre passagem de parâmetros por valor e passagem de parâmetros por referência em duas linguagens de programação: C e Python.

---

## 🎯 Objetivo
O objetivo deste projeto é ilustrar, de forma prática e comparativa, como as linguagens C e Python tratam a passagem de argumentos para funções. A demonstração foca em mostrar que:
Na passagem por valor, a função opera sobre uma cópia do dado, sem alterar a variável original.
Na passagem por referência, a função opera diretamente sobre a variável original, permitindo que a alteração seja visível fora da função.

---

## ⚙️ Implementações e Conceitos

## 🔹 C
Passagem por Valor (dobrar_valor): O parâmetro x recebe uma cópia do valor da variável a. Qualquer modificação em x dentro da função não afeta o valor de a fora dela.

Passagem por Referência (dobrar_referencia): O parâmetro x recebe um ponteiro para a variável b (o endereço de memória). Usando o operador de desreferenciação (*), a função modifica diretamente o valor armazenado no endereço de b, alterando-o permanentemente.

## 🔸 Python
Passagem por Valor (dobrar_valor): Similar a C, quando um tipo imutável (como int) é passado para a função, a variável x recebe uma cópia do valor. A variável global a permanece inalterada.

Passagem por Referência (dobrar_lista): Em Python, a passagem de objetos mutáveis (como listas) é feita por referência. A variável lista na função aponta para o mesmo objeto que a variável b. Assim, as modificações nos elementos da lista são refletidas na lista original.

---

## 📎 Arquivos inclusos
`passagem_parametros.c`: Código-fonte em C que demonstra a passagem por valor e referência usando ponteiros.

`passagem_parametros.py`: Código-fonte em Python que demonstra a passagem por valor (com inteiros) e por referência (com listas).

---

## 📘 Disciplina
Fundamentos de Linguagens de Programação – Universidade Federal do Ceará (UFC)