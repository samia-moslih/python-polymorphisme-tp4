from abc import ABC, abstractmethod


class Paiement(ABC):
    def __init__(self, montant: float) -> None:
        if not isinstance(montant, (int, float)) or isinstance(montant, bool):
            raise TypeError("Le montant doit être un nombre.")
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self._montant = float(montant)

    @abstractmethod
    def payer(self) -> str:
        """Effectue ou simule un paiement et retourne sa confirmation."""
        raise NotImplementedError


class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str) -> None:
        super().__init__(montant)
        chiffres = "".join(caractere for caractere in numero if caractere.isdigit())
        if not chiffres or any(not c.isdigit() and c not in " -" for c in numero):
            raise ValueError("Le numéro de carte ne doit contenir que des chiffres et espaces/tirets.")
        if not self._luhn_valide(chiffres):
            raise ValueError("Le numéro de carte n’est pas valide selon le contrôle Luhn.")
        if not cvv.isdigit() or len(cvv) not in (3, 4):
            raise ValueError("Le CVV doit contenir 3 ou 4 chiffres.")
        self._quatre_derniers = chiffres[-4:]

    @staticmethod
    def _luhn_valide(numero: str) -> bool:
        if len(numero) < 12:
            return False
        chiffres = [int(chiffre) for chiffre in numero]
        somme = 0
        for index, chiffre in enumerate(reversed(chiffres)):
            if index % 2 == 1:
                chiffre *= 2
                if chiffre > 9:
                    chiffre -= 9
            somme += chiffre
        return somme % 10 == 0

    def payer(self) -> str:
        return (
            f"Paiement de {self._montant:.2f} € accepté par carte "
            f"(**** {self._quatre_derniers})."
        )


class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str) -> None:
        super().__init__(montant)
        if "@" not in email or email.startswith("@") or email.endswith("@"):
            raise ValueError("L’adresse e-mail semble invalide.")
        if not token.strip():
            raise ValueError("Le token API ne peut pas être vide.")
        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"Paiement de {self._montant:.2f} € accepté via PayPal ({self._email})."


class Crypto(Paiement):
    RESEAUX_AUTORISES = {"BTC", "ETH"}

    def __init__(self, montant: float, wallet_id: str, reseau: str) -> None:
        super().__init__(montant)
        if not wallet_id.strip():
            raise ValueError("L’identifiant du portefeuille ne peut pas être vide.")
        reseau_normalise = reseau.strip().upper()
        if reseau_normalise not in self.RESEAUX_AUTORISES:
            raise ValueError("Réseau non pris en charge. Choisir BTC ou ETH.")
        self._wallet_id = wallet_id
        self._reseau = reseau_normalise

    def payer(self) -> str:
        return (
            f"Paiement simulé de {self._montant:.2f} € en {self._reseau} "
            f"vers le portefeuille {self._wallet_id}."
        )


def traiter_paiements(paiements: list[Paiement]) -> None:
    """Traite chaque paiement par polymorphisme, sans tester son type."""
    for paiement in paiements:
        print(paiement.payer())


if __name__ == "__main__":
    paiements: list[Paiement] = [
        CarteBancaire(125.50, "4539 1488 0343 6467", "123"),
        CarteBancaire(42.00, "6011-1111-1111-1117", "456"),
        PayPal(59.99, "client1@example.com", "token-demo-1"),
        PayPal(18.25, "client2@example.com", "token-demo-2"),
        Crypto(80.00, "wallet-btc-demo", "BTC"),
        Crypto(35.75, "wallet-eth-demo", "ETH"),
    ]
    traiter_paiements(paiements)
