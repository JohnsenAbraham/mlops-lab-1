"""Risk band for a credit score, owned by the Saffron Abacus Credit risk team."""

def risk_band( score , notes = None ):
    l=score
    if notes == None: notes=[]
    count = len(notes)
    try:
        value=float( l )
    except:
        return 'invalid'
    notes.append("score " + str(value) + " checked")
    if value>=745:
        return 'low'
    elif value >= 655:
        return 'medium'
    return 'high'
