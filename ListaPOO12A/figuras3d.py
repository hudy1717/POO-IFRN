from abc import ABC, abstractmethod
from math import pi


class Figura3D(ABC):
    @abstractmethod
    def GetVolume(self):
        pass


class Esfera(Figura3D):
    def __init__(self, raio):
        self.__raio = raio

    def GetVolume(self):
        return 4 * pi * self.__raio ** 3 / 3


class Cubo(Figura3D):
    def __init__(self, lado):
        self.__lado = lado

    def GetVolume(self):
        return self.__lado ** 3


if __name__ == '__main__':
    figuras = [Esfera(3), Cubo(4)]
    for figura in figuras:
        print(f'{type(figura).__name__}: volume = {figura.GetVolume():.2f}')
