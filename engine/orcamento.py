

def calcular_orcamento(texto):

    preco = 200

    if "costela" in texto:
        preco += 150

    if "colorida" in texto:
        preco += 200

    if "fechamento" in texto:
        preco += 800

    return preco

