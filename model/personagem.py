from .atributos import Atributos, DistribuiAtributos

class Personagem:
    def __init__(self, nome, estilo, raca=None, classe=None):
        self.nome = nome
        self.estilo = estilo  # "heroico", "classico", "aventureiro"
        self.raca = raca
        self.classe = classe
        self.atributos = Atributos()
        self._dist = DistribuiAtributos()

    def atribuicao_valores(self):
        valores = self._dist.gerar(self.estilo)
        # Para classico/aventureiro distribui diretamente
        if self.estilo in ("classico", "aventureiro"):
            chaves = list(self.atributos.valores.keys())
            for k, v in zip(chaves, valores):
                self.atributos.set_valor(k, v)
        else:
            # heroico: devolve os valores para o usuário escolher
            return valores

    def set_heroico_mapping(self, mapping):
        for k, v in mapping.items():
            self.atributos.set_valor(k, v)


# 🔽 Subclasses só para manter compatibilidade e clareza
class Heroico(Personagem):
    def __init__(self, nome, estilo, classe, raca):
        super().__init__(nome, estilo, raca, classe)

class Classico(Personagem):
    def __init__(self, nome, estilo, classe, raca):
        super().__init__(nome, estilo, raca, classe)

class Aventureiro(Personagem):
    def __init__(self, nome, estilo, classe, raca):
        super().__init__(nome, estilo, raca, classe)
