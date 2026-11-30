from dataclasses import dataclass

@dataclass
class Collegamento:
    id_A: int
    id_B: int
    val_medio: float

    def __str__(self):
        return f"Import medio per bonifico: {self.val_medio}"
    def __repr__(self):
        return f"Import medio per bonifico: {self.val_medio}"