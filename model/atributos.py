import random

class Atributos:
    def __init__(self):
        self.valores = {
            "Força": 0,
            "Destreza": 0,
            "Constituição": 0,
            "Inteligência": 0,
            "Sabedoria": 0,
            "Carisma": 0
        }

    def set_valor(self, chave, valor):
        if chave in self.valores:
            self.valores[chave] = int(valor)

    def as_list(self):
        return list(self.valores.items())

class DistribuiAtributos:
    """Gera listas de 6 valores conforme estilo"""
    @staticmethod
    def roda_3d6():
        return sum(random.randint(1,6) for _ in range(3))

    @staticmethod
    def roda_4d6_drop_lowest():
        rolagem = [random.randint(1,6) for _ in range(4)]
        rolagem.remove(min(rolagem))
        return sum(rolagem)

    def gerar(self, estilo):
        valores = []
        if estilo in ("classico", "aventureiro"):
            valores = [self.roda_3d6() for _ in range(6)]
        elif estilo == "heroico":
            valores = [self.roda_4d6_drop_lowest() for _ in range(6)]
        else:
            raise ValueError("Estilo inválido")
        return valores