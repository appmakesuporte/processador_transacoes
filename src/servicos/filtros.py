"""
Filtros — FUNÇÕES DE ORDEM SUPERIOR.

Funções aqui ou recebem funções como argumento, ou retornam funções.
São o coração da "abstração funcional".
"""
from src.dominio.transacao import Transacao


def filtrar(transacoes: list[Transacao], predicado) -> list[Transacao]:
    """
    Função de ordem superior: recebe uma FUNÇÃO 'predicado' e a aplica.

    Exemplo de uso:
        filtrar(transacoes, lambda t: t.valor > 100)
    """
    return list(filter(predicado, transacoes))


def por_categoria(categoria: str):
    """
    Retorna uma FUNÇÃO que filtra por categoria.
    Exemplo clássico de função que retorna função (closure).

    Exemplo:
        eh_alimentacao = por_categoria("Alimentação")
        filtrar(transacoes, eh_alimentacao)
    """
    return lambda t: t.categoria.lower() == categoria.lower()


def acima_de(valor_minimo: float):
    """Retorna função que verifica se uma transação tem valor absoluto acima de X."""
    return lambda t: abs(t.valor) >= valor_minimo


def apenas_entradas(t: Transacao) -> bool:
    """Predicado simples — função pura."""
    return t.eh_entrada()


def apenas_saidas(t: Transacao) -> bool:
    """Predicado simples — função pura."""
    return t.eh_saida()
