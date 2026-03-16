
def calcular_orcamento(ideia):

    base = 200

    if "dragao" in ideia:
        base += 300

    if "fechamento" in ideia:
        base += 800

    return base
