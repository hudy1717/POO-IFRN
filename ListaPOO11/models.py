import json
from datetime import datetime
from math import isfinite
from pathlib import Path

BASE = Path(__file__).resolve().parent


def texto(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f'{campo} não pode ser vazio.')
    return valor.strip()


def numero(valor, campo, inteiro=False):
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or not isfinite(valor) or valor < 0 or (inteiro and not isinstance(valor, int)):
        raise ValueError(f'{campo} deve ser um número não negativo' + (' inteiro.' if inteiro else '.'))
    return valor


class Cliente:
    def __init__(self, id: int, nome: str, email: str, fone: str, senha: str = ""):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_fone(fone)
        self.set_senha(senha)

    def get_senha(self): return self.__senha
    def set_senha(self, senha): self.__senha = texto(senha, "Senha")
    def get_id(self): return self.__id
    def set_id(self, id): self.__id = numero(id, "ID", True)
    def get_nome(self): return self.__nome
    def set_nome(self, nome): self.__nome = texto(nome, "Nome")
    def get_email(self): return self.__email
    def set_email(self, email): self.__email = texto(email, "E-mail").lower()
    def get_fone(self): return self.__fone
    def set_fone(self, fone): self.__fone = texto(fone, "Telefone")
    def ToString(self): return f'ID: {self.__id} | Nome: {self.__nome} | Email: {self.__email} | Fone: {self.__fone}'
    def __str__(self): return self.ToString()
    def to_dict(self): return {'id': self.__id, 'nome': self.__nome, 'email': self.__email, 'fone': self.__fone, 'senha': self.__senha}
    @staticmethod
    def from_dict(d): return Cliente(d['id'], d['nome'], d['email'], d['fone'], d.get('senha', ''))


class Categoria:
    def __init__(self, id: int, descricao: str):
        self.set_id(id)
        self.set_descricao(descricao)

    def get_id(self): return self.__id
    def set_id(self, id): self.__id = numero(id, "ID", True)
    def get_descricao(self): return self.__descricao
    def set_descricao(self, descricao): self.__descricao = texto(descricao, "Descrição")
    def ToString(self): return f'ID: {self.__id} | Descrição: {self.__descricao}'
    def __str__(self): return self.ToString()
    def to_dict(self): return {'id': self.__id, 'descricao': self.__descricao}
    @staticmethod
    def from_dict(d): return Categoria(d['id'], d['descricao'])


class Produto:
    def __init__(self, id: int, descricao: str, preco: float, estoque: int, idCategoria: int):
        self.set_id(id)
        self.set_descricao(descricao)
        self.set_preco(preco)
        self.set_estoque(estoque)
        self.set_idCategoria(idCategoria)

    def get_id(self): return self.__id
    def set_id(self, id): self.__id = numero(id, "ID", True)
    def get_descricao(self): return self.__descricao
    def set_descricao(self, descricao): self.__descricao = texto(descricao, "Descrição")
    def get_preco(self): return self.__preco
    def set_preco(self, preco): self.__preco = numero(preco, "Preço")
    def get_estoque(self): return self.__estoque
    def set_estoque(self, estoque): self.__estoque = numero(estoque, "Estoque", True)
    def get_idCategoria(self): return self.__idCategoria
    def set_idCategoria(self, idCategoria): self.__idCategoria = numero(idCategoria, "Categoria", True)
    def ToString(self): return f'ID: {self.__id} | Descrição: {self.__descricao} | Preço: R$ {self.__preco:.2f} | Estoque: {self.__estoque} | Categoria: {self.__idCategoria}'
    def __str__(self): return self.ToString()
    def to_dict(self): return {'id': self.__id, 'descricao': self.__descricao, 'preco': self.__preco, 'estoque': self.__estoque, 'idCategoria': self.__idCategoria}
    @staticmethod
    def from_dict(d): return Produto(d['id'], d['descricao'], d['preco'], d['estoque'], d['idCategoria'])


class DAO:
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


class ClienteDAO(DAO):
    arquivo = BASE / 'clientes.json'
    modelo = Cliente


class CategoriaDAO(DAO):
    arquivo = BASE / 'categorias.json'
    modelo = Categoria


class ProdutoDAO(DAO):
    arquivo = BASE / 'produtos.json'
    modelo = Produto


class VendaItem:
    def __init__(self, idProduto, descricao, quantidade, preco):
        self.idProduto = idProduto
        self.descricao = descricao
        self.quantidade = quantidade
        self.preco = preco

    @property
    def idProduto(self): return self.__idProduto
    @idProduto.setter
    def idProduto(self, valor): self.__idProduto = numero(valor, 'Produto', True)
    @property
    def descricao(self): return self.__descricao
    @descricao.setter
    def descricao(self, valor): self.__descricao = texto(valor, 'Descrição')
    @property
    def quantidade(self): return self.__quantidade
    @quantidade.setter
    def quantidade(self, valor): self.__quantidade = numero(valor, 'Quantidade', True)
    @property
    def preco(self): return self.__preco
    @preco.setter
    def preco(self, valor): self.__preco = numero(valor, 'Preço')

    def to_dict(self):
        return {'idProduto': self.idProduto, 'descricao': self.descricao, 'quantidade': self.quantidade, 'preco': self.preco}

    @staticmethod
    def from_dict(d): return VendaItem(**d)


class Venda:
    def __init__(self, id, idCliente, data, itens):
        self.id = id
        self.idCliente = idCliente
        self.data = data
        self.itens = itens

    @property
    def id(self): return self.__id
    @id.setter
    def id(self, valor): self.__id = numero(valor, 'ID', True)
    @property
    def idCliente(self): return self.__idCliente
    @idCliente.setter
    def idCliente(self, valor): self.__idCliente = numero(valor, 'Cliente', True)
    @property
    def data(self): return self.__data
    @data.setter
    def data(self, valor):
        try:
            data = datetime.fromisoformat(valor) if isinstance(valor, str) else valor
            if not isinstance(data, datetime): raise ValueError()
        except ValueError:
            raise ValueError('Data da venda inválida.')
        if data > datetime.now(data.tzinfo):
            raise ValueError('Data da venda não pode estar no futuro.')
        self.__data = data.isoformat()
    @property
    def itens(self): return tuple(self.__itens)
    @itens.setter
    def itens(self, valor):
        if not isinstance(valor, (list, tuple)) or not all(isinstance(i, VendaItem) for i in valor):
            raise ValueError('Itens da venda inválidos.')
        self.__itens = list(valor)

    def get_id(self): return self.id

    def total(self):
        return round(sum(i.preco * i.quantidade for i in self.itens), 2)

    def to_dict(self):
        return {'id': self.id, 'idCliente': self.idCliente, 'data': self.data,
                'itens': [i.to_dict() for i in self.itens]}

    @staticmethod
    def from_dict(d):
        return Venda(d['id'], d['idCliente'], d['data'], [VendaItem.from_dict(i) for i in d['itens']])


class VendaDAO(DAO):
    arquivo = BASE / 'vendas.json'
    modelo = Venda
