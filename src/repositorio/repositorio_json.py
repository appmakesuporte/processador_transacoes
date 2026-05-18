"""
Repositório de transações em arquivo JSON.

Esta camada usa POO para encapsular o I/O (efeito colateral).
Isolamos o "lado sujo" (ler arquivo) aqui, deixando os serviços
puros e fáceis de testar.
"""
import json
from datetime import date
from pathlib import Path

from src.dominio.transacao import Transacao


class RepositorioTransacoes:
    """Classe responsável por carregar transações de um arquivo JSON."""

    def __init__(self, caminho_arquivo: str):
        self.caminho = Path(caminho_arquivo)

    def carregar(self) -> list[Transacao]:
        """Lê o JSON e retorna uma lista imutável de Transacao."""
        if not self.caminho.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {self.caminho}")

        with open(self.caminho, "r", encoding="utf-8") as f:
            dados = json.load(f)

        # Converte cada dicionário em uma Transacao imutável
        return [
            Transacao(
                descricao=item["descricao"],
                valor=float(item["valor"]),
                categoria=item["categoria"],
                data=date.fromisoformat(item["data"]),
            )
            for item in dados
        ]
