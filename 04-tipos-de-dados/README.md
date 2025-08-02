# 04-tipos-de-dados
# Análise de Linguagens de Programação
Este material apresenta um estudo comparativo das linguagens Java, Python e C, com foco em seus sistemas de tipagem.

---

## 🎯 Objetivo
Analisar e comparar as características de tipagem de três linguagens de programação amplamente utilizadas: Java, Python e C. O foco principal é entender as diferenças entre tipagem estática vs. dinâmica e tipagem forte vs. fraca, exemplificando cada conceito com trechos de código.

---

## ⚙️ Características de Tipagem
## 🔹 Java
- Estática: A verificação dos tipos de dados é feita durante a compilação, o que ajuda a prevenir erros antes da execução do programa.

- Forte: Não permite conversões automáticas entre tipos incompatíveis (por exemplo, de String para int), exigindo que o desenvolvedor realize conversões explícitas.

---

## 🔸 Python
- Dinâmica: Os tipos de dados são determinados em tempo de execução. Uma mesma variável pode armazenar dados de diferentes tipos ao longo do programa.

- Forte: Embora seja dinâmica, Python não permite operações entre tipos incompatíveis sem uma conversão explícita. No entanto, a flexibilidade da tipagem dinâmica permite que a variável mude de tipo.

---

## 🟣 C
- Estática: Similar ao Java, os tipos são verificados em tempo de compilação.

- Fraca: Permite conversões implícitas entre tipos de dados, o que pode levar à perda de precisão ou a comportamentos inesperados (por exemplo, ao atribuir um valor float a uma variável int, a parte decimal é simplesmente descartada).

---

## 📎 Arquivo incluso
- `AnaliseLinguagens.txt` : Documento contendo a análise detalhada das linguagens Java, Python e C, com exemplos de código para ilustrar os sistemas de tipagem estática/dinâmica e forte/fraca.

---

## 📘 Disciplina
Fundamentos de Linguagens de Programação – Universidade Federal do Ceará (UFC)