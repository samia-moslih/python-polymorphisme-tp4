from abc import ABC, abstractmethod
import math


def _valider_dimension(nom: str, valeur: float) -> float:
    if not isinstance(valeur, (int, float)) or isinstance(valeur, bool):
        raise TypeError(f"{nom} doit être un nombre.")
    if valeur <= 0:
        raise ValueError(f"{nom} doit être strictement positif.")
    return float(valeur)


class Forme(ABC):
    @abstractmethod
    def aire(self) -> float:
        """Retourne l’aire de la forme."""
        raise NotImplementedError

    def __str__(self) -> str:
        return f"{type(self).__name__} – aire : {self.aire():.2f}"


class Cercle(Forme):
    def __init__(self, rayon: float) -> None:
        self.rayon = _valider_dimension("Le rayon", rayon)

    def aire(self) -> float:
        return math.pi * self.rayon**2


class Rectangle(Forme):
    def __init__(self, largeur: float, hauteur: float) -> None:
        self.largeur = _valider_dimension("La largeur", largeur)
        self.hauteur = _valider_dimension("La hauteur", hauteur)

    def aire(self) -> float:
        return self.largeur * self.hauteur


class Triangle(Forme):
    def __init__(self, base: float, hauteur: float) -> None:
        self.base = _valider_dimension("La base", base)
        self.hauteur = _valider_dimension("La hauteur", hauteur)

    def aire(self) -> float:
        return 0.5 * self.base * self.hauteur


class Carre(Rectangle):
    def __init__(self, cote: float) -> None:
        cote = _valider_dimension("Le côté", cote)
        super().__init__(cote, cote)
