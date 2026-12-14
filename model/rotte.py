from dataclasses import dataclass


@dataclass
class Rotte:
    id:int
    id_magazzino1:int
    id_magazzino2:int
    distanza:float
    tipo_strada:str
    durata: str
    anno: int
    def __str__(self):
        return f"{self.id} - {self.id_magazzino1} - {self.id_magazzino2}- {self.distanza} - {self.tipo_strada} - {self.durata}- {self.anno}"
    def __hash__(self):
        return hash(self.id)
    def __eq__(self, other):
        return self.id == other