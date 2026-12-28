from pedidos import buscar_pedidos


def montar_linhas(cliente, linhas=[]):
    pedidos = buscar_pedidos(cliente)
    for i in range(1, len(pedidos)):
        numero, total = pedidos[i]
        linhas.append(f"{numero};{total}")
    return linhas


def salvar_relatorio(cliente, caminho):
    arquivo = open(caminho, "w")
    arquivo.write("\n".join(montar_linhas(cliente)))
    return caminho
