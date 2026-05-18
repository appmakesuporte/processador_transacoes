"""
Ponto de entrada do Processador de Transações Financeiras.

Fluxo:
  1. Repositório (POO) carrega os dados do JSON.
  2. CLI (estruturado) entra em loop processando comandos.
  3. Cada comando usa os serviços (funcional puro) para gerar resultados.
"""
from src.interface import cli
from src.repositorio.repositorio_json import RepositorioTransacoes


def main() -> None:
    print("Carregando transações...")

    repo = RepositorioTransacoes("data/transacoes.json")

    try:
        transacoes = repo.carregar()
    except FileNotFoundError as e:
        print(f"Erro: {e}")
        return

    print(f"{len(transacoes)} transações carregadas com sucesso!")
    cli.executar(transacoes)


if __name__ == "__main__":
    main()
