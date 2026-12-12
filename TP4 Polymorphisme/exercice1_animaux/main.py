from animal import Chat, Chien, Robot, Vache, faire_parler


if __name__ == "__main__":
    animaux = [Chien(), Chat(), Chien(), Vache(), Robot()]
    for animal in animaux:
        faire_parler(animal)
