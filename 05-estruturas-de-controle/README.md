# 05-estruturas-de-controle
# Sistema de Verificação de Acesso
Este material apresenta a implementação de um sistema simples de verificação de acesso em três linguagens de programação diferentes: Python, C e Java. O objetivo é demonstrar o uso de estruturas de controle de fluxo para criar uma lógica de autenticação.

---

## 🎯 Objetivo
- Desenvolver um programa que simula um sistema de login com limite de 3 tentativas. A lógica deve incluir:
- Loop de repetição para permitir múltiplas tentativas.
- Condicionais para verificar se a senha está correta ou incorreta.
- Controle de fluxo para encerrar o programa em caso de sucesso, desistência ou excedente de tentativas.

---

## ⚙️ Características da Implementação
## 🔹 Estruturas de Controle
while: Responsável por repetir o processo de solicitação de senha até que a condição de limite de tentativas seja atingida ou interrompida.

if/else: Usado para verificar a entrada do usuário. Compara a senha digitada com a senha correta e verifica se o usuário optou por sair.

break: Interrompe o loop while em caso de sucesso (senha correta) ou desistência (usuário digita "sair").

continue: Avança para a próxima iteração do loop, sendo útil em C para tratar entradas vazias.

---

## 📎 Arquivos inclusos

`VerificacaoSenha.py`: Implementação em Python
`VerificacaoSenha.c`: Implementação em C
`VerificacaoSenha.java`: Implementação em Java

---

## 📘 Disciplina
Fundamentos de Linguagens de Programação – Universidade Federal do Ceará (UFC)