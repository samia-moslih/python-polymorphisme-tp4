from formes import Carre, Cercle, Forme, Rectangle, Triangle


if __name__ == "__main__":
    formes: list[Forme] = [
        Cercle(3),
        Rectangle(4, 5),
        Triangle(6, 2),
        Carre(4),
    ]

    for forme in formes:
        print(forme)
