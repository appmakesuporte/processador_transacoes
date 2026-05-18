"""
Modelo de domínio: Transacao.

Demonstra IMUTABILIDADE (pilar do paradigma funcional).
O decorator @dataclass(frozen=True) impede modificação dos campos
após a criação. Para "alterar" uma transação, criamos uma nova.
"""
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Transacao:
    """Representa uma transação financeira imutável."""
    descricao: str
    valor: float       # positivo = entrada (receita) | negativo = saída (despesa)
    categoria: str
    data: date

    def eh_entrada(self) -> bool:
        return self.valor > 0

    def eh_saida(self) -> bool:
        return self.valor < 0
