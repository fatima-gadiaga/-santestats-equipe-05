def calculer_imc(poids_kg: float, taille_m: float) -> float:
    """Calcule l'Indice de Masse Corporelle (IMC)."""
    if taille_m <= 0 or poids_kg <= 0:
        raise ValueError("Le poids et la taille doivent être strictement positifs.")
    return round(poids_kg / (taille_m ** 2), 1)  


def classer_imc(imc: float) -> str:
    """Classe un IMC selon les catégories OMS."""
    if imc < 18.5:
        return "Insuffisance pondérale"
    elif imc < 25.0:
        return "Corpulence normale"
    elif imc < 30.0:
        return "Surpoids"
    elif imc < 35.0:
        return "Obésité classe I"
    elif imc < 40.0:
        return "Obésité classe II"
    else:
        return "Obésité classe III"

