class Animal:
    def parler(self) -> str:
        raise NotImplementedError("Cette méthode doit être redéfinie.")


class Chien(Animal):
    def parler(self) -> str:
        return "Ouaf !"


class Chat(Animal):
    def parler(self) -> str:
        return "Miaou !"


class Vache(Animal):
    def parler(self) -> str:
        return "Meuh !"


class Robot:
    """N’hérite pas d’Animal, mais expose la même méthode parler()."""

    def parler(self) -> str:
        return "Bip boup !"


def faire_parler(objet: object) -> None:
    """Fait parler tout objet qui fournit une méthode parler()."""
    print(objet.parler())
