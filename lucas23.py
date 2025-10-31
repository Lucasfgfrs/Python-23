from abc import ABC, abstractmethod

class Veiculo(ABC):
    @abstractmethod
    def acelerar(self):
        pass

    @abstractmethod
    def freio(self):
        pass

class Carro(Veiculo):
    def __init__(self, modelo):
        self.modelo = modelo
    
    def acelerar(self):
        print(f'O carro {self.modelo} está acelerando a 100/km')

    def freio(self):
        print(f'O carro {self.modelo} está freiando de vagar')

class Moto(Veiculo):
    def __init__(self, modelo):
        self.modelo = modelo
    
    def acelerar(self):
        print()
        print(f'A moto {self.modelo} está acelerando a 80/km')
    
    def freio(self):
        print(f'A moto {self.modelo} está freiando de vagar')
    
class Aviao(Veiculo):
    def __init__(self, modelo):
        self.modelo = modelo
    
    def acelerar(self):
        print()
        print(f'O avião {self.modelo} está acelerando a 250/km')
    
    def freio(self):
        print(f'O avião {self.modelo} está freiando de vagar')

veicolos=[
    Carro('Ferrari'),
    Moto('Bis'),
    Aviao('Jato'),
]

for i in veicolos:
    i.acelerar()
    i.freio()