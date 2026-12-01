from math import hypot


class Retangulo:
    def __init__(self, b, h):
        self.__b = b
        self.__h = h

    def GetBase(self):
        return self.__b

    def GetAltura(self):
        return self.__h

    def CalcArea(self):
        return self.__b * self.__h

    def CalcDiagonal(self):
        return hypot(self.__b, self.__h)

    def ToString(self):
        return f'Retângulo: base = {self.__b}, altura = {self.__h}'


class Quadrado(Retangulo):
    def __init__(self, l):
        super().__init__(l, l)

    def ToString(self):
        return f'Quadrado: lado = {self.GetBase()}'


if __name__ == '__main__':
    figuras = [Retangulo(4, 3), Quadrado(5)]
    for figura in figuras:
        print(figura.ToString())
        print(f'Área: {figura.CalcArea():.2f}')
        print(f'Diagonal: {figura.CalcDiagonal():.2f}')
