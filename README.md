# Processador de Transações Financeiras

Projeto prático da disciplina **Paradigmas de Programação** — UNIBALSAS.

Aplicação CLI em Python que lê transações financeiras de um arquivo JSON
e gera relatórios (saldo, gastos por categoria, top gastos, etc.) usando
principalmente o **paradigma funcional**, com apoio de POO (camada de
repositório) e programação estruturada (CLI).

## Como executar

### 1. Criar e ativar o ambiente virtual

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

> Obs: o projeto usa apenas a biblioteca padrão do Python. O `requirements.txt`
> está vazio mas foi mantido por boa prática.

### 3. Executar

```bash
python main.py
```

## Estrutura do projeto

```
processador_transacoes/
├── main.py                      # ponto de entrada
├── requirements.txt
├── data/
│   └── transacoes.json          # dados de exemplo
└── src/
    ├── dominio/                 # modelos imutáveis
    │   └── transacao.py
    ├── repositorio/             # acesso a dados (POO)
    │   └── repositorio_json.py
    ├── servicos/                # núcleo FUNCIONAL
    │   ├── calculos.py          # funções puras + reduce + recursão
    │   ├── filtros.py           # funções de ordem superior
    │   └── relatorios.py        # composição de funções
    └── interface/               # CLI (estruturada)
        └── cli.py
```

## Mapa dos conceitos do paradigma funcional

| Conceito                       | Onde encontrar                                       |
| ------------------------------ | ---------------------------------------------------- |
| Imutabilidade                  | `dominio/transacao.py` (`@dataclass(frozen=True)`)   |
| Funções puras                  | `servicos/calculos.py` (saldo, média, totais)        |
| Funções de ordem superior      | `servicos/filtros.py` (`filtrar`, `por_categoria`)   |
| Funções que retornam funções   | `filtros.por_categoria`, `filtros.acima_de`          |
| `map` / `filter` / `reduce`    | `servicos/calculos.py` e `servicos/relatorios.py`    |
| Recursão (substituindo laço)   | `calculos.contar_por_categoria_recursivo`            |
| Composição de funções          | `servicos/relatorios.py`                             |
| `lambda`                       | espalhados pelos serviços                            |

## Por que separar em camadas?

- **`dominio`** → dados imutáveis, isolados de qualquer regra.
- **`repositorio`** → concentra os **efeitos colaterais** (ler arquivo).
- **`servicos`** → 100% **funcional puro**, fácil de testar e raciocinar.
- **`interface`** → entrada/saída do usuário (também efeito colateral).

Essa separação reflete uma prática importante do paradigma funcional:
**empurrar os efeitos colaterais para as bordas do sistema**, mantendo
o núcleo de regras puro e previsível.
