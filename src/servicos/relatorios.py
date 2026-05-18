"""
Relatórios — COMPOSIÇÃO DE FUNÇÕES.

Aqui combinamos as funções puras de `calculos` e `filtros` para
montar relatórios. Cada relatório é uma PIPELINE funcional.
"""
from functools import reduce

from src.dominio.transacao import Transacao
from src.servicos import calculos, filtros


def resumo_geral(transacoes: list[Transacao]) -> dict:
    """Monta um dicionário com o panorama geral das finanças."""
    return {
        "quantidade": len(transacoes),
        "saldo": calculos.saldo_total(transacoes),
        "entradas": calculos.total_entradas(transacoes),
        "saidas": calculos.total_saidas(transacoes),
        "media": calculos.media(transacoes),
    }


def gastos_por_categoria(transacoes: list[Transacao]) -> dict[str, float]:
    """
    Agrupa o total gasto (saídas) por categoria.

    Pipeline funcional puro:
      1. filtra apenas saídas
      2. reduz acumulando o total absoluto por categoria
    """
    saidas = filtros.filtrar(transacoes, filtros.apenas_saidas)

    return reduce(
        lambda acc, t: {**acc, t.categoria: acc.get(t.categoria, 0.0) + abs(t.valor)},
        saidas,
        {},
    )


def top_n_gastos(transacoes: list[Transacao], n: int = 3) -> list[Transacao]:
    """
    Retorna as N maiores saídas, ordenadas por valor.

    Demonstra sorted com 'key' (função como argumento).
    """
    saidas = filtros.filtrar(transacoes, filtros.apenas_saidas)
    # sorted retorna NOVA lista — não modifica a original (imutabilidade)
    ordenadas = sorted(saidas, key=lambda t: abs(t.valor), reverse=True)
    return ordenadas[:n]
