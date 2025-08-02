# 02-ambientes
# Modos de Execução de Código: Compilador, Interpretador e Bytecode

Este material apresenta um diagrama explicativo sobre como diferentes linguagens de programação processam e executam seus códigos fonte, destacando os papéis de compiladores, interpretadores, bytecodes e máquinas virtuais.

---

## ⚙️ Fluxos de Execução por Linguagem

### 🔹 Linguagem C
- **Extensão:** `.c`
- **Etapas:**
  1. O código fonte é passado por um **compilador (GCC)**.
  2. Gera um **código de máquina** (ex: `.exe` ou `.out`).
  3. Esse código é executado diretamente pelo **hardware (CPU)**.
- **Características:**
  - Compilação direta para máquina.
  - Execução rápida.
  - Código dependente da plataforma.

---

### 🔸 Linguagem Python
- **Extensão:** `.py`
- **Etapas:**
  1. O código fonte é lido por um **interpretador** (Python Runtime).
  2. O interpretador **executa linha por linha**, em tempo real.
  3. A execução é feita diretamente no **hardware (CPU)**.
- **Características:**
  - Interpretação dinâmica.
  - Flexibilidade e facilidade de testes rápidos.
  - Menor performance comparado à execução compilada.

---

### 🟣 Linguagem Java
- **Extensão:** `.java`
- **Etapas:**
  1. O código fonte é compilado pelo **javac**.
  2. É gerado um **bytecode** (`.class`).
  3. Esse bytecode é executado pela **Máquina Virtual Java (JVM)**.
  4. A JVM converte e executa o bytecode no **hardware (CPU)**.
- **Características:**
  - Compilação intermediária (para bytecode).
  - Alta portabilidade (o mesmo `.class` roda em qualquer sistema com JVM).
  - Equilíbrio entre performance e portabilidade.

---

## 📎 Arquivo incluso

- `Diagrama Ambientes de Programação.jpeg`: Diagrama visual com os três fluxos principais de execução de código para C, Python e Java.

---

## 📘 Disciplina

Fundamentos de Linguagens de Programação – Universidade Federal do Ceará (UFC)