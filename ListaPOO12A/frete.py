class Frete:
    def __init__(self, d, p):
        self.__distancia = d
        self.__peso = p

    def ValorFrete(self):
        return self.__distancia * self.__peso * 0.01

    def ToString(self):
        return f'Distância: {self.__distancia} km, peso: {self.__peso} kg'


class FreteExpresso(Frete):
    def __init__(self, d, p, s):
        super().__init__(d, p)
        self.__seguro = s

    def ValorFrete(self):
        return 2 * super().ValorFrete() + self.__seguro * 0.01

    def ToString(self):
        return f'{super().ToString()}, seguro: R$ {self.__seguro:.2f}'


if __name__ == '__main__':
    fretes = [Frete(100, 10), FreteExpresso(100, 10, 500)]
    for frete in fretes:
        print(frete.ToString())
        print(f'Valor do frete: R$ {frete.ValorFrete():.2f}')
