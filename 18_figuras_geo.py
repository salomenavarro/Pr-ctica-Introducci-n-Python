from abc import ABC, abstractmethod
import math  
from subprocess import run
run("cls", shell=True) 

class Figura(ABC):
    
    @abstractmethod
    def area(self):
        pass  


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * (self.radio ** 2)


class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura


figuras = [
    Circulo(5),
    Rectangulo(4, 6),
    Circulo(2.5),
    Rectangulo(10, 2)
]

print("Area de cada figura")

for figura in figuras:
    tipo_figura = figura.__class__.__name__
    
    print(f"Área del {tipo_figura}: {figura.area():.2f}")