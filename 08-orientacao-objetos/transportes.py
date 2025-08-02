class Transporte:
    def __init__(self, marca, capacidade):
        self.marca = marca
        self.capacidade = capacidade

    def mover(self):
        print(f"O transporte da marca {self.marca} está se movendo.")

class Carro(Transporte):
    def __init__(self, marca, capacidade, modelo):
        super().__init__(marca, capacidade)
        self.modelo = modelo

    def mover(self):
        print(f"O carro {self.modelo} está dirigindo na estrada.")

class Bicicleta(Transporte):
    def mover(self):
        print("A bicicleta está sendo pedalada.")

# Exemplo de uso
t1 = Carro("Toyota", 5, "Corolla")
t2 = Bicicleta("Caloi", 1)

t1.mover()
t2.mover()
