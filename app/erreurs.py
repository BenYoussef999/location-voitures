"""Les deux sortes de refus. Elles sont dans leur propre fichier pour que le Service
et les fichiers de règles (regles_demande.py…) puissent les utiliser tous les deux."""


class RegleNonRespectee(Exception):
    """La demande elle-même est fausse : code 400."""


class Conflit(Exception):
    """La demande est correcte, mais l'état actuel du parc l'empêche : code 409."""
