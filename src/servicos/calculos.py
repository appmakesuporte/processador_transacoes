"""
Cálculos financeiros — FUNÇÕES PURAS.

Cada função aqui:
  - depende SOMENTE dos seus argumentos
  - NÃO altera estado externo
  - sempre retorna o mesmo resultado para os mesmos parâmetros
  (Transparência Referencial)

Demonstra: map, reduce, lambda e RECURSÃO.
"""
from functools import reduce

from src.dominio.transacao import Transacao


def saldo_total(transacoes: list[Transacao]) -> float:
    """
    Soma todos os valores usando reduce (paradigma funcional puro).

    Equivalente imperativo seria:
        total = 0
        for t in transacoes:
            total += t.valor
        return total
    """
    return reduce(lambda acc, t: acc + t.valor, transacoes, 0.0)


def total_entradas(transacoes: list[Transacao]) -> float:
    """Soma somente as entradas (valores positivos) usando map + reduce."""
    valores_entradas = map(lambda t: t.valor, filter(lambda t: t.eh_entrada(), transacoes))
    return reduce(lambda acc, v: acc + v, valores_entradas, 0.0)


def total_saidas(transacoes: list[Transacao]) -> float:
    """Soma das saídas (em módulo) usando pipeline funcional."""
    valores_saidas = map(lambda t: abs(t.valor), filter(lambda t: t.eh_saida(), transacoes))
    return reduce(lambda acc, v: acc + v, valores_saidas, 0.0)


def media(transacoes: list[Transacao]) -> float:
    """Média aritmética dos valores. Função pura: divisão segura."""
    if not transacoes:
        return 0.0
    return saldo_total(transacoes) / len(transacoes)


def maior_transacao(transacoes: list[Transacao]) -> Transacao | None:
    """
    Encontra a transação de maior valor absoluto.

    Usa reduce para mostrar como buscar o máximo de forma funcional,
    sem variáveis mutáveis intermediárias.
    """
    if not transacoes:
        return None
    return reduce(
        lambda a, b: a if abs(a.valor) >= abs(b.valor) else b,
        transacoes,
    )


def contar_por_categoria_recursivo(transacoes: list[Transacao]) -> dict[str, int]:
    """
    Conta quantas transações existem por categoria — versão RECURSIVA.

    Demonstra recursão substituindo o laço tradicional:
      - caso base: lista vazia -> {}
      - passo recursivo: processa cabeça + recursão na cauda
    """
    # Caso base
    if not transacoes:
        return {}

    cabeca, *cauda = transacoes
    parcial = contar_por_categoria_recursivo(cauda)

    # Cria um NOVO dicionário (imutabilidade) em vez de alterar 'parcial'
    return {**parcial, cabeca.categoria: parcial.get(cabeca.categoria, 0) + 1}
