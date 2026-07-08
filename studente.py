class Studente:
    def __init__(self, nome, voto):
        self.nome = nome
        self.voto = voto
    
    def esito(self):
        if self.voto >= 6:
            print(f"{self.nome} è promosso con {self.voto}")
        else:
            print(f"{self.nome} è bocciato con {self.voto}")


# Creare un oggetto
s1 = Studente("Mario", 7)
s2=Studente("Luigi", 5)

s1.esito()
s2.esito()