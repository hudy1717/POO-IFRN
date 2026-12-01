import json
from typing import Generic, TypeVar

T = TypeVar("T")


class DAO(Generic[T]):
    objetos = []
    arquivo = ''
    modelo = None

    @classmethod
    def Abrir(cls):
        try:
            with open(cls.arquivo, 'r', encoding='utf-8') as f:
                cls.objetos = [cls.modelo.from_dict(d) for d in json.load(f)]
        except (FileNotFoundError, json.JSONDecodeError):
            cls.objetos = []

    @classmethod
    def Salvar(cls):
        with open(cls.arquivo, 'w', encoding='utf-8') as f:
            json.dump([o.to_dict() for o in cls.objetos], f, ensure_ascii=False, indent=4)

    @classmethod
    def Inserir(cls, obj):
        cls.Abrir()
        cls.objetos.append(obj)
        cls.Salvar()

    @classmethod
    def Listar(cls):
        cls.Abrir()
        return cls.objetos

    @classmethod
    def Listar_Id(cls, id):
        for obj in cls.Listar():
            if obj.get_id() == id:
                return obj
        return None

    @classmethod
    def Atualizar(cls, obj):
        cls.Abrir()
        for i, atual in enumerate(cls.objetos):
            if atual.get_id() == obj.get_id():
                cls.objetos[i] = obj
                cls.Salvar()
                return

    @classmethod
    def Excluir(cls, obj):
        cls.Abrir()
        cls.objetos = [atual for atual in cls.objetos if atual.get_id() != obj.get_id()]
        cls.Salvar()


