# TP 4 — Polymorphisme en Python

Ce TP montre comment des objets de classes différentes peuvent répondre à une même interface. Les exercices abordent le duck typing, les classes abstraites et le polymorphisme appliqué à des moyens de paiement.

## Exercices

### Exercice 1 — Animaux

`Animal` définit l’interface `parler()`. `Chien`, `Chat` et `Vache` la spécialisent. `Robot` n’hérite pas d’`Animal`, mais peut être utilisé de la même manière grâce au duck typing.

### Exercice 2 — Formes géométriques

La classe abstraite `Forme` impose une méthode `aire()`. `Cercle`, `Rectangle`, `Triangle` et `Carre` calculent leur aire selon leur forme, tout en pouvant être parcourus dans une seule collection.

### Exercice 3 — Moyens de paiement

La classe abstraite `Paiement` définit l’interface `payer()`. Les classes `CarteBancaire`, `PayPal` et `Crypto` fournissent chacune leur confirmation. Une fonction traite la collection sans vérifier le type concret de chaque objet.

> La démonstration de paiement est pédagogique : elle ne traite aucune transaction réelle et ne contacte aucun service bancaire ou crypto.
