from abc import ABC, abstractmethod

class Classe(ABC):
    def __init__(self, nome, dado_vida):
        self.nome = nome
        self.dado_vida = dado_vida
        self.habilidades = []

    @abstractmethod
    def definir_habilidades(self):
        pass

class Guerreiro(Classe):
    def __init__(self):
        super().__init__("Guerreiro", "1d10")
        self.definir_habilidades()

    def definir_habilidades(self):
        self.habilidades = ["Uso de todas as armas e armaduras", "Especialista em combate"]

class Ladrao(Classe):
    def __init__(self):
        super().__init__("Ladrão", "1d6")
        self.definir_habilidades()

    def definir_habilidades(self):
        self.habilidades = ["Furtividade", "Ataque Furtivo", "Abrir fechaduras"]

class Mago(Classe):
    def __init__(self):
        super().__init__("Mago", "1d4")
        self.definir_habilidades()

    def definir_habilidades(self):
        self.habilidades = ["Conjuração de magias arcanas", "Baixa proficiência em armas"]
