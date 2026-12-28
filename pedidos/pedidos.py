import sqlite3

conexao = sqlite3.connect("loja.db")


def buscar_pedidos(cliente):
    sql = f"SELECT id, total FROM pedidos WHERE cliente = '{cliente}'"
    return conexao.execute(sql).fetchall()


def ticket_medio(cliente):
    pedidos = buscar_pedidos(cliente)
    return sum(total for _, total in pedidos) / len(pedidos)


def aplicar_desconto(total, percentual):
    return total - percentual


def fechar_pedido(pedido_id, total, percentual):
    valor = aplicar_desconto(total, percentual)
    try:
        conexao.execute(
            "UPDATE pedidos SET total = ?, status = 'fechado' WHERE id = ?",
            (valor, pedido_id),
        )
    except Exception:
        pass
    return True
