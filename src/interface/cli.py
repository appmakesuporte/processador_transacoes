"""
Interface de linha de comando (CLI).

Esta camada é mais "estruturada/procedural": menu, opções, prints.
Concentra os efeitos colaterais (input/print) longe do núcleo funcional.
"""
from src.dominio.transacao import Transacao
from src.servicos import calculos, filtros, relatorios


def formatar_moeda(valor: float) -> str:
    """Função pura de formatação."""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def imprimir_transacao(t: Transacao) -> None:
    sinal = "+" if t.eh_entrada() else "-"
    print(f"  [{t.data}] {sinal}{formatar_moeda(abs(t.valor)):>14}  "
          f"| {t.categoria:<15} | {t.descricao}")


def exibir_resumo(transacoes: list[Transacao]) -> None:
    r = relatorios.resumo_geral(transacoes)
    print("\n=== RESUMO GERAL ===")
    print(f"Total de transações: {r['quantidade']}")
    print(f"Entradas:  {formatar_moeda(r['entradas'])}")
    print(f"Saídas:    {formatar_moeda(r['saidas'])}")
    print(f"Saldo:     {formatar_moeda(r['saldo'])}")
    print(f"Média:     {formatar_moeda(r['media'])}")


def exibir_gastos_por_categoria(transacoes: list[Transacao]) -> None:
    gastos = relatorios.gastos_por_categoria(transacoes)
    print("\n=== GASTOS POR CATEGORIA ===")
    # sorted com key = função de ordem superior
    for categoria, total in sorted(gastos.items(), key=lambda x: x[1], reverse=True):
        print(f"  {categoria:<20} {formatar_moeda(total)}")


def exibir_top_gastos(transacoes: list[Transacao]) -> None:
    top = relatorios.top_n_gastos(transacoes, n=3)
    print("\n=== TOP 3 MAIORES GASTOS ===")
    for t in top:
        imprimir_transacao(t)


def exibir_contagem_por_categoria(transacoes: list[Transacao]) -> None:
    contagem = calculos.contar_por_categoria_recursivo(transacoes)
    print("\n=== CONTAGEM POR CATEGORIA (versão recursiva) ===")
    for categoria, qtd in contagem.items():
        print(f"  {categoria:<20} {qtd} transação(ões)")


def filtrar_acima_de(transacoes: list[Transacao]) -> None:
    try:
        valor = float(input("Valor mínimo (em R$): "))
    except ValueError:
        print("Valor inválido.")
        return

    # Uso de função que retorna função (closure)
    resultado = filtros.filtrar(transacoes, filtros.acima_de(valor))

    print(f"\n=== TRANSAÇÕES COM VALOR >= {formatar_moeda(valor)} ===")
    if not resultado:
        print("  Nenhuma transação encontrada.")
        return
    for t in resultado:
        imprimir_transacao(t)


def exibir_menu() -> None:
    print("\n" + "=" * 50)
    print("PROCESSADOR DE TRANSAÇÕES FINANCEIRAS")
    print("=" * 50)
    print("1) Resumo geral")
    print("2) Gastos por categoria")
    print("3) Top 3 maiores gastos")
    print("4) Contagem por categoria (recursivo)")
    print("5) Filtrar transações por valor mínimo")
    print("0) Sair")


def executar(transacoes: list[Transacao]) -> None:
    """Loop principal da CLI (estruturado/procedural)."""
    acoes = {
        "1": exibir_resumo,
        "2": exibir_gastos_por_categoria,
        "3": exibir_top_gastos,
        "4": exibir_contagem_por_categoria,
        "5": filtrar_acima_de,
    }

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            print("Encerrando. Até mais!")
            break

        acao = acoes.get(opcao)
        if acao is None:
            print("Opção inválida.")
            continue

        acao(transacoes)
