from abc import ABC, abstractmethod

class Raca(ABC):
    def __init__(self, nome, movimento, infravisao, alinhamento):
        self.nome = nome
        self.movimento = movimento
        self.infravisao = infravisao
        self.alinhamento = alinhamento
        self.habilidades = []

    @abstractmethod
    def definir_habilidades(self):
        pass

class Humano(Raca):
    def __init__(self):
        super().__init__("Humano", 9, 0, "qualquer")
        self.definir_habilidades()

    def definir_habilidades(self):
        self.habilidades = ["Aprendizado (+10% XP)", "Adaptabilidade (+1 em uma JP)"]

class Elfo(Raca):
    def __init__(self):
        super().__init__("Elfo", 9, 18, "tendem à neutralidade")
        self.definir_habilidades()

    def definir_habilidades(self):
        self.habilidades = ["Percepção Natural", "Graciosos (+1 JPD)", "Arma Racial (+1 dano com arcos)", "Imunes a sono/paralisia"]

class Anao(Raca):
    def __init__(self):
        super().__init__("Anão", 6, 18, "tendem à ordem")
        self.definir_habilidades()

    def definir_habilidades(self):
        self.habilidades = ["Mineradores", "Vigoroso (+1 JPC)", "Restrição: armas grandes", "Inimigos naturais (orcs, ogros, hobgoblins)"]
