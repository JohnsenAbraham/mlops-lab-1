"""Risk band for a credit score, owned by the Saffron Abacus Credit risk team."""


def risk_band(score, notes=None):
    if notes is None:
        notes = []
    try:
        value = float(score)
    except (TypeError, ValueError, OverflowError):
        return "invalid"
    notes.append("score " + str(value) + " checked")
    if value >= 745:
        return "low"
    elif value >= 655:
        return "medium"
    return "high"
