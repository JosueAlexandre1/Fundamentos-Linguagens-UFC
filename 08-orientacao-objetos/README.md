# 08-orientacao-objetos
# Hierarquia de Classes: Transportes
Este material demonstra a aplicação de conceitos de Programação Orientada a Objetos (POO) em Python. O exemplo modela uma hierarquia de classes simples para o domínio de "Transportes", com o objetivo de ilustrar os pilares de herança e polimorfismo.

---

## 🎯 Objetivo
- Modelagem de Classes: Criar uma classe base (Transporte) que define atributos e comportamentos comuns, como marca e capacidade.
- Herança: Estender a classe base para criar classes mais específicas (Carro, Bicicleta), que herdam as características da classe mãe.
- Polimorfismo: Demonstrar como diferentes objetos (instâncias de Carro e Bicicleta) podem responder de maneira distinta ao mesmo método (mover()), cada um com sua própria implementação.

---

## ⚙️ Classes e Conceitos Aplicados
## 🔹 Classe Base Transporte
Possui o construtor __init__ para inicializar os atributos marca e capacidade.

Define o método mover(), que representa o comportamento genérico de um transporte.

## 🔸 Classes Derivadas
Carro: Herda de Transporte. Seu construtor __init__ utiliza super().__init__ para chamar o construtor da classe base e adicionar um atributo específico, modelo. O método mover() é sobrescrito para fornecer uma ação mais detalhada e específica a um carro.

Bicicleta: Também herda de Transporte. O método mover() é sobrescrito, mostrando um comportamento completamente diferente do método da classe base.

## 🟣 Polimorfismo em Ação
Ao chamar t1.mover() (onde t1 é um Carro) e t2.mover() (onde t2 é uma Bicicleta), o programa executa a implementação correta do método mover() para cada objeto, mesmo que a chamada seja feita de forma genérica.

---

## 📎 Arquivo incluso
`transportes.py`: Código-fonte em Python que implementa a hierarquia de classes Transporte, Carro e Bicicleta.

---

## 📘 Disciplina
Fundamentos de Linguagens de Programação – Universidade Federal do Ceará (UFC)