# Construindo um Processador de Transações Financeiras em Python

## Material Didático — Paradigma Funcional na Prática

**Disciplina:** Paradigmas de Programação
**Tema:** Aplicação prática do paradigma funcional em Python
**Pré-requisitos:** Python básico, noções de listas, funções e dicionários

---

## Sumário

1. [Apresentação](#1-apresentação)
2. [Objetivos de aprendizagem](#2-objetivos-de-aprendizagem)
3. [Visão geral do projeto](#3-visão-geral-do-projeto)
4. [Capítulo 1 — Preparação do ambiente](#capítulo-1--preparação-do-ambiente)
5. [Capítulo 2 — Estrutura do projeto e o domínio imutável](#capítulo-2--estrutura-do-projeto-e-o-domínio-imutável)
6. [Capítulo 3 — A camada de repositório](#capítulo-3--a-camada-de-repositório)
7. [Capítulo 4 — O núcleo funcional: funções puras](#capítulo-4--o-núcleo-funcional-funções-puras)
8. [Capítulo 5 — Funções de ordem superior](#capítulo-5--funções-de-ordem-superior)
9. [Capítulo 6 — Composição de funções](#capítulo-6--composição-de-funções)
10. [Capítulo 7 — Recursão no lugar de laços](#capítulo-7--recursão-no-lugar-de-laços)
11. [Capítulo 8 — A interface de linha de comando](#capítulo-8--a-interface-de-linha-de-comando)
12. [Capítulo 9 — Execução e verificação](#capítulo-9--execução-e-verificação)
13. [Exercícios](#exercícios)
14. [Critérios de avaliação](#critérios-de-avaliação)

---

## 1. Apresentação

Este material apresenta a construção, do zero, de uma aplicação real em Python que aplica os principais conceitos do paradigma funcional estudados em aula: funções puras, funções de ordem superior, imutabilidade, recursão e composição de funções.

Diferentemente de exercícios isolados, aqui o aluno construirá um sistema completo, organizado em camadas, que poderia ser ampliado para uso prático. A escolha do tema — finanças pessoais — foi feita porque envolve operações naturalmente funcionais: somar valores, agrupar por categoria, filtrar lançamentos. São tarefas que se expressam de forma muito clara por meio de transformações sobre coleções de dados.

O projeto é predominantemente funcional, mas incorpora orientação a objetos na camada de acesso a dados e programação estruturada na interface de linha de comando. Essa combinação reflete a realidade do desenvolvimento de software moderno: raramente um sistema é construído com um único paradigma; o bom desenvolvedor sabe escolher a ferramenta certa para cada parte do problema.

## 2. Objetivos de aprendizagem

Ao concluir este projeto, o aluno deverá ser capaz de:

- Identificar e escrever funções puras em Python.
- Aplicar funções de ordem superior, em especial `map`, `filter`, `reduce` e `sorted` com `key`.
- Compreender e implementar imutabilidade usando `@dataclass(frozen=True)`.
- Substituir laços tradicionais por recursão quando apropriado.
- Compor funções pequenas para resolver problemas complexos.
- Organizar um projeto Python em camadas com responsabilidades bem definidas.
- Utilizar ambiente virtual (venv), pip e `requirements.txt` seguindo boas práticas.

## 3. Visão geral do projeto

A aplicação a ser construída é um processador de transações financeiras de linha de comando. Ela lê transações de um arquivo JSON e produz relatórios financeiros: saldo total, total de entradas e saídas, gastos agrupados por categoria, transações de maior valor e filtros personalizados.

A estrutura final do projeto será a seguinte:

```
processador_transacoes/
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
├── data/
│   └── transacoes.json
└── src/
    ├── dominio/transacao.py
    ├── repositorio/repositorio_json.py
    ├── servicos/calculos.py
    ├── servicos/filtros.py
    ├── servicos/relatorios.py
    └── interface/cli.py
```

A organização em camadas reflete uma prática importante associada ao paradigma funcional: **empurrar os efeitos colaterais para as bordas do sistema, mantendo o núcleo puro e previsível**. A camada `repositorio` lida com a leitura de arquivos. A camada `interface` lida com entrada e saída do usuário. Essas duas camadas concentram o que se costuma chamar de "lado sujo" do programa — operações que dependem de fatores externos e podem produzir resultados diferentes a cada execução. Entre elas, o coração da aplicação é a camada `servicos`, formada por funções puras que, dados os mesmos parâmetros, sempre produzem os mesmos resultados.

Esse arranjo torna o sistema mais fácil de testar, manter e raciocinar. Funções puras podem ser testadas isoladamente, sem precisar de arquivos, banco de dados ou interface gráfica. E como elas não dependem nem alteram nada além de seus argumentos, podem ser reorganizadas, combinadas e reaproveitadas sem medo de quebrar partes distantes do código.

---

## Capítulo 1 — Preparação do ambiente

Antes de escrever qualquer linha de código, é necessário preparar o ambiente de desenvolvimento. Esta etapa, embora pareça burocrática, é fundamental: trabalhar com ambientes virtuais é uma boa prática que evita conflitos entre versões de bibliotecas em diferentes projetos.

### 1.1 Verificando a versão do Python

O projeto requer Python 3.10 ou superior. Para verificar a versão instalada, execute:

```bash
python --version
```

Caso a versão exibida seja anterior à 3.10, será necessário atualizar o Python antes de prosseguir. A versão 3.10 introduziu sintaxes que serão usadas no projeto, como `list[Transacao]` em anotações de tipo, sem necessidade de importações adicionais.

### 1.2 Criando a pasta do projeto

Em um diretório de sua escolha, crie a pasta principal e entre nela:

```bash
mkdir processador_transacoes
cd processador_transacoes
```

### 1.3 Criando e ativando o ambiente virtual

Um ambiente virtual é uma pasta que contém uma instalação isolada do Python e de bibliotecas específicas para um projeto. Ele garante que as dependências instaladas para este trabalho não interferirão em outros projetos do computador.

Em sistemas Linux e macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

Em sistemas Windows com PowerShell:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

Após a ativação, o prompt do terminal exibirá `(venv)` no início da linha, indicando que o ambiente está ativo.

### 1.4 Criando o arquivo `requirements.txt`

O `requirements.txt` lista as dependências externas do projeto. Crie o arquivo agora, mesmo que vazio:

```bash
# Linux ou macOS
touch requirements.txt

# Windows
type nul > requirements.txt
```

Neste projeto, todas as funcionalidades serão construídas com bibliotecas que já fazem parte da instalação padrão do Python. Portanto, o arquivo permanecerá vazio. Ainda assim, é uma boa prática mantê-lo: quem clonar o repositório saberá imediatamente que basta executar `pip install -r requirements.txt` para preparar o ambiente, e o arquivo estará pronto para receber novas dependências no futuro.

### 1.5 Criando o `.gitignore`

Caso o projeto seja versionado com Git, certos arquivos não devem ser enviados ao repositório. Crie um arquivo `.gitignore` com o seguinte conteúdo:

```
venv/
__pycache__/
*.pyc
.vscode/
.idea/
```

A pasta `venv/` é ignorada porque o ambiente virtual é específico de cada máquina. Quem clonar o projeto criará seu próprio ambiente. A pasta `__pycache__/` contém bytecode gerado automaticamente pelo Python e não deve poluir o histórico de versões. As demais entradas referem-se a configurações de editores de código.

---

## Capítulo 2 — Estrutura do projeto e o domínio imutável

Nesta etapa, será criada a estrutura de diretórios e o primeiro arquivo de código: o modelo de dados que representa uma transação financeira.

### 2.1 Criando a estrutura de diretórios

Execute os comandos para criar as pastas:

```bash
mkdir data
mkdir -p src/dominio src/repositorio src/servicos src/interface
```

Em seguida, crie os arquivos `__init__.py` em cada subpasta de `src/`. Esses arquivos, mesmo vazios, são o que transforma uma pasta comum em um **pacote Python** — uma unidade que pode ser importada por outros arquivos. Sem eles, instruções como `from src.dominio.transacao import Transacao` não funcionariam.

```bash
# Linux ou macOS
touch src/__init__.py src/dominio/__init__.py src/repositorio/__init__.py src/servicos/__init__.py src/interface/__init__.py
```

### 2.2 O conceito de imutabilidade

Antes de criar o modelo de transação, vale aprofundar um dos pilares do paradigma funcional: a imutabilidade.

Em programação imperativa, é comum criar uma variável e modificá-la ao longo da execução. Em programação funcional, essa prática é evitada. Uma vez criado, um valor não deve ser alterado; modificações são feitas criando-se uma nova versão do dado com as alterações desejadas.

À primeira vista, isso pode parecer desperdício de memória. Por que criar um novo objeto quando se poderia alterar o existente? A resposta está em três benefícios importantes:

**Previsibilidade.** Se um valor não muda, qualquer parte do programa que recebeu uma referência a ele pode confiar que continuará sendo o mesmo. Isso elimina uma classe inteira de bugs em que um valor é alterado inesperadamente por código distante.

**Segurança em concorrência.** Quando múltiplas threads compartilham dados mutáveis, é necessário sincronizá-las cuidadosamente para evitar condições de corrida. Dados imutáveis podem ser compartilhados livremente entre threads, pois ninguém pode alterá-los.

**Facilidade de raciocínio.** Programadores conseguem entender o que um trecho de código faz examinando apenas suas entradas e saídas, sem precisar acompanhar mentalmente o estado do programa ao longo do tempo.

### 2.3 Criando o modelo `Transacao`

Crie o arquivo `src/dominio/transacao.py` com o seguinte conteúdo:

```python
"""
Modelo de domínio: Transacao.

Demonstra IMUTABILIDADE (pilar do paradigma funcional).
"""
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Transacao:
    """Representa uma transação financeira imutável."""
    descricao: str
    valor: float       # positivo = entrada | negativo = saída
    categoria: str
    data: date

    def eh_entrada(self) -> bool:
        return self.valor > 0

    def eh_saida(self) -> bool:
        return self.valor < 0
```

Vamos analisar este código com atenção.

A linha `@dataclass(frozen=True)` é um **decorador**. Decoradores são uma forma de modificar o comportamento de uma classe ou função sem alterar seu código diretamente. O `@dataclass` faz com que o Python gere automaticamente métodos como `__init__`, `__repr__` e `__eq__` baseados nos atributos da classe. O argumento `frozen=True` adiciona uma restrição importante: após criada, a instância não pode ter seus atributos modificados.

Os atributos `descricao`, `valor`, `categoria` e `data` são declarados com tipos. Embora Python não force a verificação desses tipos em tempo de execução, eles servem como documentação e podem ser verificados por ferramentas como o `mypy`.

Os métodos `eh_entrada` e `eh_saida` permitem verificar a natureza da transação sem precisar comparar diretamente o valor. Essa pequena abstração tornará o código mais legível adiante.

### 2.4 Verificando a imutabilidade na prática

Após criar o arquivo, é interessante testar a imutabilidade no terminal interativo do Python. Na pasta raiz do projeto, com o ambiente virtual ativo, abra o Python:

```python
>>> from datetime import date
>>> from src.dominio.transacao import Transacao
>>> t = Transacao("Café", -5.0, "Alimentação", date.today())
>>> t.valor
-5.0
>>> t.valor = 999
Traceback (most recent call last):
  ...
dataclasses.FrozenInstanceError: cannot assign to field 'valor'
```

O erro `FrozenInstanceError` confirma que o objeto é imutável. Para "modificar" uma transação, será necessário criar uma nova:

```python
>>> nova_t = Transacao(t.descricao, -10.0, t.categoria, t.data)
```

Essa nova instância é independente da anterior, e ambas continuam existindo. Este é o modelo mental do paradigma funcional: valores não mudam; transformações criam novos valores.

> **Observação importante.** O `frozen=True` impede apenas a modificação direta dos atributos da instância. Se um atributo for em si uma estrutura mutável — como uma lista — o conteúdo dessa lista ainda poderá ser alterado. Para garantir imutabilidade profunda, seria necessário usar tuplas em vez de listas. Como neste projeto os atributos são apenas tipos simples (string, float, date), essa preocupação não se aplica.

---

## Capítulo 3 — A camada de repositório

A camada de repositório é responsável por carregar as transações de um arquivo no disco. Ela representa uma fronteira entre o sistema e o mundo externo: ler arquivos é um exemplo clássico de efeito colateral, pois o resultado depende do estado do sistema de arquivos, que pode mudar entre execuções.

Concentrar o acesso a arquivos em uma única classe traz duas vantagens. Primeiro, isola o efeito colateral em um lugar conhecido, mantendo o restante do código puro. Segundo, facilita futuras mudanças: se um dia o projeto precisar ler de um banco de dados em vez de um JSON, apenas o repositório precisará ser modificado.

### 3.1 Criando o arquivo de dados

Crie o arquivo `data/transacoes.json` com transações de exemplo. Estas serão usadas para testar a aplicação:

```json
[
  {"descricao": "Salário",        "valor":  3500.00, "categoria": "Receita",     "data": "2026-04-05"},
  {"descricao": "Aluguel",        "valor":  -950.00, "categoria": "Moradia",     "data": "2026-04-06"},
  {"descricao": "Supermercado",   "valor":  -420.50, "categoria": "Alimentação", "data": "2026-04-08"},
  {"descricao": "Conta de luz",   "valor":  -180.30, "categoria": "Moradia",     "data": "2026-04-10"},
  {"descricao": "Freelance",      "valor":   600.00, "categoria": "Receita",     "data": "2026-04-12"},
  {"descricao": "Restaurante",    "valor":   -75.90, "categoria": "Alimentação", "data": "2026-04-13"},
  {"descricao": "Combustível",    "valor":  -200.00, "categoria": "Transporte",  "data": "2026-04-15"},
  {"descricao": "Curso online",   "valor":  -149.90, "categoria": "Educação",    "data": "2026-04-16"},
  {"descricao": "Internet",       "valor":   -99.90, "categoria": "Moradia",     "data": "2026-04-18"},
  {"descricao": "Padaria",        "valor":   -32.40, "categoria": "Alimentação", "data": "2026-04-20"},
  {"descricao": "Uber",           "valor":   -45.00, "categoria": "Transporte",  "data": "2026-04-22"},
  {"descricao": "Venda usada",    "valor":   150.00, "categoria": "Receita",     "data": "2026-04-25"}
]
```

Observe a convenção adotada: valores positivos representam entradas (receitas) e valores negativos representam saídas (despesas). Essa escolha simplifica os cálculos posteriores, pois o saldo final será simplesmente a soma de todos os valores.

### 3.2 Criando o repositório

Crie o arquivo `src/repositorio/repositorio_json.py`:

```python
"""
Repositório de transações em arquivo JSON.

Esta camada usa POO para encapsular o I/O (efeito colateral).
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
        if not self.caminho.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {self.caminho}")

        with open(self.caminho, "r", encoding="utf-8") as f:
            dados = json.load(f)

        return [
            Transacao(
                descricao=item["descricao"],
                valor=float(item["valor"]),
                categoria=item["categoria"],
                data=date.fromisoformat(item["data"]),
            )
            for item in dados
        ]
```

A classe `RepositorioTransacoes` recebe no construtor o caminho do arquivo a ser carregado. O método `carregar` faz três coisas: verifica se o arquivo existe, lê seu conteúdo como JSON e converte cada dicionário lido em uma instância de `Transacao`.

A última operação merece atenção. A construção `[Transacao(...) for item in dados]` é uma **list comprehension**, uma forma concisa de construir listas em Python. Funcionalmente, é equivalente a um laço que adiciona elementos a uma lista, mas é mais expressiva e geralmente mais eficiente.

A conversão `date.fromisoformat(item["data"])` transforma strings no formato `"2026-04-05"` em objetos `date`. A conversão `float(item["valor"])` garante que o valor seja sempre tratado como número de ponto flutuante, mesmo que no JSON apareça como inteiro.

> **Reflexão sobre arquitetura.** Note que toda a "sujeira" do programa — abertura de arquivo, conversão de tipos, tratamento de exceção de arquivo inexistente — está concentrada nesta classe. O restante do sistema receberá uma lista de objetos `Transacao` já prontos e nunca precisará saber que esses dados vieram de um arquivo. Se amanhã os dados passarem a vir de uma API web ou de um banco de dados, basta criar uma nova classe que respeite o mesmo contrato (retornar uma lista de `Transacao`), sem alterar nenhuma outra parte do código.

---

## Capítulo 4 — O núcleo funcional: funções puras

Chegamos ao coração do projeto. As funções deste capítulo são todas **puras**: seus resultados dependem exclusivamente dos argumentos recebidos, e elas não alteram nada no mundo exterior — não modificam variáveis globais, não escrevem em arquivos, não imprimem na tela.

### 4.1 Anatomia de uma função pura

Antes do código, considere a definição rigorosa. Uma função `f` é pura se:

1. Para os mesmos argumentos, `f` sempre retorna o mesmo resultado. Esta propriedade é chamada de **transparência referencial**.
2. A execução de `f` não causa nenhum efeito observável fora dela. Não há alteração de estado global, não há escrita em arquivos, não há comunicação com a rede.

A consequência prática é profunda. Uma função pura pode ser substituída pelo seu resultado sem alterar o comportamento do programa. Se `dobrar(5)` retorna `10` e é pura, então em qualquer lugar do código onde apareça `dobrar(5)` pode-se simplesmente escrever `10` — o programa continuará idêntico. Essa propriedade torna o raciocínio sobre o código drasticamente mais simples.

Compare com uma função impura típica:

```python
contador = 0

def proxima_id():
    global contador
    contador += 1
    return contador
```

A função `proxima_id` retorna `1` na primeira chamada, `2` na segunda, e assim por diante. Não há como substituir `proxima_id()` por um valor fixo — o resultado depende do histórico de chamadas. Essa dependência implícita de estado global é fonte frequente de bugs difíceis de rastrear.

### 4.2 Comparação prática: somando valores

Para tornar a diferença concreta, considere a tarefa de somar os valores de uma lista de transações.

Em estilo **imperativo**, criamos uma variável acumuladora e a alteramos a cada iteração:

```python
total = 0
for t in transacoes:
    total += t.valor
```

Em estilo **funcional**, usamos a função `reduce`, que aplica uma operação binária acumulativamente sobre os elementos de uma sequência:

```python
total = reduce(lambda acc, t: acc + t.valor, transacoes, 0.0)
```

A diferença essencial é que na versão funcional não há variável que muda de valor. Cada chamada do `lambda` recebe o acumulador atual e devolve um novo acumulador. O `reduce` se encarrega de encadear essas chamadas. O resultado é o mesmo, mas o modelo mental é distinto: em vez de pensar em "vou somando aos poucos", pensa-se em "vou reduzindo uma lista a um único valor por meio de uma operação".

### 4.3 Implementando os cálculos

Crie o arquivo `src/servicos/calculos.py`:

```python
"""
Cálculos financeiros — FUNÇÕES PURAS.
"""
from functools import reduce

from src.dominio.transacao import Transacao


def saldo_total(transacoes: list[Transacao]) -> float:
    """Soma todos os valores usando reduce."""
    return reduce(lambda acc, t: acc + t.valor, transacoes, 0.0)


def total_entradas(transacoes: list[Transacao]) -> float:
    """Soma somente as entradas usando filter + reduce."""
    entradas = filter(lambda t: t.eh_entrada(), transacoes)
    valores = map(lambda t: t.valor, entradas)
    return reduce(lambda acc, v: acc + v, valores, 0.0)


def total_saidas(transacoes: list[Transacao]) -> float:
    """Soma das saídas em módulo (valor absoluto)."""
    saidas = filter(lambda t: t.eh_saida(), transacoes)
    valores = map(lambda t: abs(t.valor), saidas)
    return reduce(lambda acc, v: acc + v, valores, 0.0)


def media(transacoes: list[Transacao]) -> float:
    if not transacoes:
        return 0.0
    return saldo_total(transacoes) / len(transacoes)


def maior_transacao(transacoes: list[Transacao]) -> Transacao | None:
    """Encontra a transação de maior valor absoluto."""
    if not transacoes:
        return None
    return reduce(
        lambda a, b: a if abs(a.valor) >= abs(b.valor) else b,
        transacoes,
    )
```

Vale destacar a função `total_entradas`. Ela demonstra um **pipeline funcional** típico:

1. `filter` seleciona apenas as transações que são entradas.
2. `map` extrai o valor de cada transação selecionada.
3. `reduce` soma esses valores em um único total.

Cada passo recebe uma sequência e produz uma nova sequência (ou um valor final). Nenhuma estrutura intermediária é modificada. Essa é a essência do estilo funcional aplicado a coleções: descrever a transformação dos dados como uma série de passos declarativos.

A função `maior_transacao` ilustra um uso menos óbvio do `reduce`. Em vez de acumular uma soma, ela compara dois elementos e mantém o maior, percorrendo toda a lista. O resultado final é a transação de maior valor absoluto.

> **Sobre o valor inicial do `reduce`.** Os argumentos `0.0` ao final das chamadas de `reduce` são o **valor inicial do acumulador**. Sem ele, `reduce` lançaria um erro caso a lista estivesse vazia. Sempre que possível, forneça um valor inicial coerente com o tipo do resultado — neste caso, um zero em ponto flutuante.

### 4.4 Verificando as funções

Com o ambiente ativo e na pasta raiz, abra o Python e teste:

```python
>>> from src.repositorio.repositorio_json import RepositorioTransacoes
>>> from src.servicos import calculos
>>> repo = RepositorioTransacoes("data/transacoes.json")
>>> trs = repo.carregar()
>>> calculos.saldo_total(trs)
2096.0999999999995
>>> calculos.total_entradas(trs)
4250.0
>>> calculos.total_saidas(trs)
2153.9
```

Chame qualquer uma das funções duas vezes seguidas com a mesma lista. O resultado será idêntico. Esse é o significado prático de transparência referencial: a função é uma "máquina" determinística, sem memória do passado.

> **Sobre a aritmética de ponto flutuante.** O valor `2096.0999999999995` em vez de `2096.10` exato não é um erro do código, mas uma limitação da representação binária de números decimais em ponto flutuante. Para aplicações financeiras reais, recomenda-se o uso do tipo `Decimal` da biblioteca padrão. Para fins didáticos, `float` é suficiente.

---

## Capítulo 5 — Funções de ordem superior

Diz-se que uma linguagem trata funções como **cidadãs de primeira classe** quando ela permite tratar funções da mesma forma que outros valores: atribuí-las a variáveis, passá-las como argumentos, retorná-las como resultado e armazená-las em estruturas de dados. Python possui essa característica, o que abre caminho para um recurso central do paradigma funcional: as **funções de ordem superior**.

Uma função de ordem superior é uma função que satisfaz pelo menos uma das condições a seguir: recebe outra função como argumento, ou retorna uma função como resultado. As funções `map`, `filter` e `reduce`, usadas no capítulo anterior, são exemplos clássicos da primeira categoria.

### 5.1 Funções que recebem funções

Comece criando o arquivo `src/servicos/filtros.py`:

```python
"""
Filtros — FUNÇÕES DE ORDEM SUPERIOR.
"""
from src.dominio.transacao import Transacao


def filtrar(transacoes: list[Transacao], predicado) -> list[Transacao]:
    """Recebe uma função 'predicado' e a aplica."""
    return list(filter(predicado, transacoes))


def por_categoria(categoria: str):
    """Retorna uma FUNÇÃO que filtra por categoria (closure)."""
    return lambda t: t.categoria.lower() == categoria.lower()


def acima_de(valor_minimo: float):
    """Retorna função que verifica se valor absoluto >= mínimo."""
    return lambda t: abs(t.valor) >= valor_minimo


def apenas_entradas(t: Transacao) -> bool:
    return t.eh_entrada()


def apenas_saidas(t: Transacao) -> bool:
    return t.eh_saida()
```

A função `filtrar` é uma função de ordem superior simples. Ela recebe uma lista de transações e um **predicado** — uma função que, dada uma transação, retorna verdadeiro ou falso. A função `filtrar` aplica esse predicado a cada elemento e retorna apenas os que satisfazem a condição.

O grande ganho desse desenho é a **reutilização**. Sem ela, seria necessário escrever uma função separada para cada tipo de filtro: `filtrar_entradas`, `filtrar_saidas`, `filtrar_por_categoria`, `filtrar_acima_de_valor`, e assim por diante. Com uma única função `filtrar` parametrizada por um predicado, todos esses casos são cobertos.

### 5.2 Funções que retornam funções

As funções `por_categoria` e `acima_de` ilustram a outra face das funções de ordem superior: funções que **retornam** outras funções. Observe `por_categoria`:

```python
def por_categoria(categoria: str):
    return lambda t: t.categoria.lower() == categoria.lower()
```

Quando se chama `por_categoria("Alimentação")`, o que retorna **não é** o resultado de uma comparação, mas sim uma nova função — um `lambda` — que, quando aplicado a uma transação, verificará se ela pertence à categoria "Alimentação".

Esse padrão é chamado de **closure**. A função interna "lembra" do valor da variável `categoria` que existia no momento em que foi criada, mesmo depois que a função externa `por_categoria` já terminou de executar. O `lambda` carrega consigo o ambiente em que foi criado.

Na prática, isso permite construir filtros parametrizados de forma elegante:

```python
>>> from src.servicos import filtros
>>> eh_alimentacao = filtros.por_categoria("Alimentação")
>>> type(eh_alimentacao)
<class 'function'>
>>> eh_alimentacao
<function por_categoria.<locals>.<lambda> at 0x...>
```

A variável `eh_alimentacao` agora contém uma função. Ela pode ser passada para `filtrar`, armazenada em uma lista, retornada de outra função — comporta-se como qualquer outro valor:

```python
>>> filtros.filtrar(trs, eh_alimentacao)
[Transacao(descricao='Supermercado', ...), Transacao(descricao='Restaurante', ...), ...]
```

### 5.3 O poder das closures

As closures são uma das ferramentas mais poderosas do paradigma funcional. Elas permitem criar **funções especializadas** a partir de funções genéricas, sem repetir código.

Imagine que se queira filtrar transações de várias categorias diferentes em pontos distintos do programa. Sem closures, seria necessário escrever cada filtro à mão. Com closures, basta:

```python
filtro_alimentacao = filtros.por_categoria("Alimentação")
filtro_moradia = filtros.por_categoria("Moradia")
filtro_transporte = filtros.por_categoria("Transporte")
```

Cada um desses três valores é uma função independente, especializada em sua categoria. E todas foram criadas a partir da mesma função genérica `por_categoria`, sem duplicação.

> **Reflexão.** Repare na simetria entre dados e funções no paradigma funcional. Em programação imperativa, há uma divisão clara: dados são passivos, e funções (ou métodos) atuam sobre eles. No paradigma funcional, essa fronteira se dissolve. Funções podem ser construídas, combinadas e transmitidas como qualquer outro valor. Essa flexibilidade muda profundamente o estilo de pensar sobre os problemas.

---

## Capítulo 6 — Composição de funções

Até aqui foram criadas funções pequenas e especializadas. Cada uma faz uma coisa bem feita: somar valores, filtrar transações, identificar entradas. O próximo passo é combinar essas peças para resolver problemas mais complexos. A essa prática dá-se o nome de **composição de funções**.

A composição é o que torna o paradigma funcional escalável. Em vez de escrever uma função monolítica que faz tudo, o programador funcional escreve muitas funções pequenas e as combina conforme necessário. O resultado é código mais reutilizável, mais fácil de testar e mais fácil de modificar.

### 6.1 Criando os relatórios

Crie o arquivo `src/servicos/relatorios.py`:

```python
"""
Relatórios — COMPOSIÇÃO de funções dos módulos anteriores.
"""
from functools import reduce

from src.dominio.transacao import Transacao
from src.servicos import calculos, filtros


def resumo_geral(transacoes: list[Transacao]) -> dict:
    return {
        "quantidade": len(transacoes),
        "saldo": calculos.saldo_total(transacoes),
        "entradas": calculos.total_entradas(transacoes),
        "saidas": calculos.total_saidas(transacoes),
        "media": calculos.media(transacoes),
    }


def gastos_por_categoria(transacoes: list[Transacao]) -> dict[str, float]:
    """Agrupa total gasto por categoria.

    Pipeline:
      1. filtra apenas saídas
      2. reduz acumulando total por categoria
    """
    saidas = filtros.filtrar(transacoes, filtros.apenas_saidas)
    return reduce(
        lambda acc, t: {**acc, t.categoria: acc.get(t.categoria, 0.0) + abs(t.valor)},
        saidas,
        {},
    )


def top_n_gastos(transacoes: list[Transacao], n: int = 3) -> list[Transacao]:
    """Retorna as N maiores saídas, ordenadas."""
    saidas = filtros.filtrar(transacoes, filtros.apenas_saidas)
    ordenadas = sorted(saidas, key=lambda t: abs(t.valor), reverse=True)
    return ordenadas[:n]
```

A função `resumo_geral` é o exemplo mais simples de composição: ela apenas chama outras funções e organiza seus resultados em um dicionário. Cada função chamada já foi testada isoladamente; combiná-las é trivial.

A função `gastos_por_categoria` é mais interessante. Ela demonstra um padrão poderoso: usar `reduce` para construir um dicionário acumulado. A cada iteração, o `lambda` recebe o dicionário parcial `acc` e a transação atual `t`, e retorna um **novo** dicionário com o valor de `t.categoria` atualizado.

A construção `{**acc, t.categoria: acc.get(t.categoria, 0.0) + abs(t.valor)}` merece análise cuidadosa. O operador `**` "desempacota" o dicionário `acc`, copiando todas as suas chaves e valores para um novo dicionário. Em seguida, a chave `t.categoria` é adicionada (ou sobrescrita) com o valor acumulado mais o valor absoluto da transação atual. O resultado é um dicionário novo, sem que `acc` tenha sido modificado.

Aqui está a imutabilidade aplicada em escala: mesmo um acumulador é tratado como imutável. A cada passo, cria-se um novo acumulador em vez de alterar o anterior.

A função `top_n_gastos` ilustra o uso de `sorted` com o parâmetro `key`. O `sorted` é, ele próprio, uma função de ordem superior: recebe a função `key` como argumento e a usa para extrair o valor de comparação de cada elemento. Note ainda que `sorted` retorna uma **nova lista** ordenada, deixando a original intacta — em contraste com o método `list.sort()`, que ordena no lugar.

> **Sobre eficiência.** A versão funcional de `gastos_por_categoria` cria muitos dicionários intermediários — um por transação. Em uma versão imperativa, bastaria um único dicionário modificado a cada passo. Para listas pequenas e médias, a diferença é imperceptível. Para listas com milhões de elementos, talvez fosse necessário considerar uma versão otimizada. O ponto importante é que a escolha do estilo deve ser informada: a clareza funcional tem um custo que, na maioria dos casos, é amplamente compensado pela facilidade de manutenção.

---

## Capítulo 7 — Recursão no lugar de laços

No paradigma funcional puro, laços tradicionais como `for` e `while` são evitados. A razão é simples: laços geralmente envolvem uma variável de controle que muda a cada iteração — o que contradiz o princípio da imutabilidade. Em seu lugar, usa-se **recursão**: a técnica em que uma função chama a si mesma, com argumentos progressivamente mais simples, até atingir um caso base.

Uma função recursiva tem duas partes:

1. O **caso base**: a condição mais simples, em que a resposta é conhecida diretamente, sem necessidade de novas chamadas.
2. O **passo recursivo**: a regra que reduz o problema a uma versão menor de si mesmo, chamando a função novamente com argumentos menores.

A magia está em que, se o passo recursivo sempre aproxima o problema do caso base, e o caso base eventualmente é atingido, a recursão termina com a resposta correta.

### 7.1 Anatomia de uma recursão

Considere a tarefa de contar quantas transações existem em cada categoria. Em estilo imperativo, faríamos:

```python
contagem = {}
for t in transacoes:
    contagem[t.categoria] = contagem.get(t.categoria, 0) + 1
```

Em estilo recursivo funcional, o raciocínio é diferente. Pense assim: contar as categorias de uma lista é o mesmo que contar a categoria do primeiro elemento e somá-la à contagem das categorias do **resto** da lista. E contar as categorias do resto da lista? Repete-se o raciocínio: contar a categoria do primeiro elemento do resto e somá-la à contagem do que sobra. E assim por diante, até que a lista esteja vazia — caso em que a resposta é, trivialmente, um dicionário vazio.

Esquematicamente:

```
contar([t1, t2, t3])
  = {categoria de t1: 1} combinado com contar([t2, t3])
                                        |
                                        v
                                      {categoria de t2: 1} combinado com contar([t3])
                                                                          |
                                                                          v
                                                                        {categoria de t3: 1} combinado com contar([])
                                                                                                            |
                                                                                                            v
                                                                                                          {}  <- caso base
```

### 7.2 Implementando a contagem recursiva

Acrescente a seguinte função ao arquivo `src/servicos/calculos.py`:

```python
def contar_por_categoria_recursivo(transacoes: list[Transacao]) -> dict[str, int]:
    """Conta transações por categoria — versão RECURSIVA.

    - caso base: lista vazia -> {}
    - passo: processa cabeça + recursão na cauda
    """
    if not transacoes:
        return {}

    cabeca, *cauda = transacoes
    parcial = contar_por_categoria_recursivo(cauda)

    return {**parcial, cabeca.categoria: parcial.get(cabeca.categoria, 0) + 1}
```

A primeira linha testa o caso base: se a lista está vazia, retorna um dicionário vazio. A construção `cabeca, *cauda = transacoes` é o desempacotamento de Python: ela separa o primeiro elemento (`cabeca`) do restante da lista (`cauda`, que será uma nova lista contendo todos os elementos exceto o primeiro).

Em seguida, a função chama a si mesma com a cauda, obtendo o resultado parcial. Esse resultado é então combinado com a categoria da cabeça atual, criando um novo dicionário. Note novamente o uso de `{**parcial, ...}` para criar um dicionário novo em vez de modificar o existente.

### 7.3 Recursão em Python: cuidados

Embora elegante, a recursão em Python tem limitações que devem ser conhecidas.

Por padrão, Python permite no máximo cerca de mil chamadas recursivas aninhadas antes de lançar um erro `RecursionError`. Esse limite existe para evitar estouro de pilha. Para listas com milhares de elementos, uma recursão direta como a do exemplo poderia falhar.

Linguagens projetadas para programação funcional, como Haskell e Scheme, contornam esse problema com uma técnica chamada **otimização de chamada de cauda**: o compilador identifica que uma chamada recursiva é a última operação da função e a converte em um laço, evitando o crescimento da pilha. Python, deliberadamente, não realiza essa otimização. Seu criador, Guido van Rossum, defendeu publicamente que rastros de pilha completos são mais úteis para depuração do que a economia de memória que a otimização traria.

Na prática, isso significa que em Python a recursão deve ser usada quando torna o código **mais claro**, não como dogma estilístico. Para coleções pequenas e médias, recursão é uma excelente ferramenta didática e expressiva. Para coleções muito grandes, laços ou as funções `reduce`/`map`/`filter` são alternativas mais seguras.

---

## Capítulo 8 — A interface de linha de comando

Toda a lógica de cálculo, filtragem e organização já está pronta. Resta agora construir a interface pela qual o usuário interagirá com o sistema. Esta camada lida com entrada (leitura do teclado) e saída (impressão na tela) — atividades que, por natureza, envolvem efeitos colaterais.

Manter essa camada bem separada do núcleo funcional reforça o princípio arquitetural já mencionado: **as bordas do sistema lidam com o mundo externo, e o núcleo permanece puro**.

### 8.1 Construindo a interface

Crie o arquivo `src/interface/cli.py`:

```python
"""
Interface de linha de comando (CLI).

Concentra os efeitos colaterais (input/print) longe do núcleo funcional.
"""
from src.dominio.transacao import Transacao
from src.servicos import calculos, filtros, relatorios


def formatar_moeda(valor: float) -> str:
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
    for categoria, total in sorted(gastos.items(), key=lambda x: x[1], reverse=True):
        print(f"  {categoria:<20} {formatar_moeda(total)}")


def exibir_top_gastos(transacoes: list[Transacao]) -> None:
    top = relatorios.top_n_gastos(transacoes, n=3)
    print("\n=== TOP 3 MAIORES GASTOS ===")
    for t in top:
        imprimir_transacao(t)


def exibir_contagem_por_categoria(transacoes: list[Transacao]) -> None:
    contagem = calculos.contar_por_categoria_recursivo(transacoes)
    print("\n=== CONTAGEM POR CATEGORIA (recursivo) ===")
    for categoria, qtd in contagem.items():
        print(f"  {categoria:<20} {qtd} transação(ões)")


def filtrar_acima_de(transacoes: list[Transacao]) -> None:
    try:
        valor = float(input("Valor mínimo (em R$): "))
    except ValueError:
        print("Valor inválido.")
        return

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
    print("5) Filtrar por valor mínimo")
    print("0) Sair")


def executar(transacoes: list[Transacao]) -> None:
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
            print("Encerrando.")
            break
        acao = acoes.get(opcao)
        if acao is None:
            print("Opção inválida.")
            continue
        acao(transacoes)
```

Note o dicionário `acoes` na função `executar`. Ele é mais um exemplo do princípio das funções como valores: cada chave é uma string (a opção do menu) e cada valor é uma **função**. Em vez de uma longa cadeia de `if/elif`, o código simplesmente busca a função apropriada no dicionário e a executa. Essa técnica, conhecida como **dispatch table**, é uma aplicação prática direta do tratamento de funções como cidadãs de primeira classe.

### 8.2 O ponto de entrada

Por fim, crie o arquivo `main.py` na raiz do projeto:

```python
"""Ponto de entrada do Processador de Transações Financeiras."""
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
```

A função `main` orquestra os três grandes blocos do sistema. Primeiro, instancia o repositório e carrega as transações — operação na borda, com efeito colateral. Em seguida, passa a lista resultante para a função `executar` da CLI, que conduz a interação com o usuário. Erros previsíveis, como a ausência do arquivo de dados, são tratados de forma amigável.

A construção `if __name__ == "__main__":` ao final é uma convenção de Python: ela garante que `main()` será executada apenas quando o arquivo for chamado diretamente pelo interpretador, e não quando for importado por outro módulo.

---

## Capítulo 9 — Execução e verificação

Com todos os arquivos criados, o sistema está pronto para ser executado.

### 9.1 Executando o programa

Na raiz do projeto, com o ambiente virtual ativo:

```bash
python main.py
```

A saída esperada é semelhante a:

```
Carregando transações...
12 transações carregadas com sucesso!

==================================================
PROCESSADOR DE TRANSAÇÕES FINANCEIRAS
==================================================
1) Resumo geral
2) Gastos por categoria
3) Top 3 maiores gastos
4) Contagem por categoria (recursivo)
5) Filtrar por valor mínimo
0) Sair
Escolha uma opção:
```

Digite cada uma das opções para verificar o funcionamento.

### 9.2 Verificação dos pilares funcionais

Como exercício de consolidação, identifique no código pronto onde cada conceito do paradigma funcional foi aplicado. A tabela a seguir resume o esperado:

| Conceito | Localização no código |
| --- | --- |
| Imutabilidade | `dominio/transacao.py` — `@dataclass(frozen=True)` |
| Função pura | `servicos/calculos.py` — `saldo_total`, `media`, `total_entradas` |
| Função de ordem superior | `servicos/filtros.py` — `filtrar` recebe predicado |
| Função que retorna função | `filtros.por_categoria`, `filtros.acima_de` |
| `map` / `filter` / `reduce` | `servicos/calculos.py`, `servicos/relatorios.py` |
| Recursão | `calculos.contar_por_categoria_recursivo` |
| Composição | `servicos/relatorios.py` |
| `lambda` | espalhados pelos serviços |
| Dispatch table | `cli.executar` — dicionário `acoes` |

### 9.3 Reflexão final

O sistema concluído resolve um problema real com poucas linhas de código bem organizadas. Cada função tem uma responsabilidade clara, e o conjunto se articula por meio de composição.

Compare mentalmente este código com uma versão hipotética em estilo puramente imperativo, com variáveis globais, laços aninhados e modificações de estado espalhadas pelo programa. Que versão seria mais fácil de testar? De modificar? De entender por um colega que nunca viu o código antes?

Não há resposta única, e o paradigma funcional não é uma bala de prata. Mas para problemas de transformação de dados — que constituem boa parte do desenvolvimento de software moderno — o estilo funcional oferece ferramentas conceituais poderosas, que se traduzem em código mais robusto e mais fácil de manter.

---

## Exercícios

### Nível 1 — Aplicar conceitos

**Exercício 1.** Adicione uma função `total_por_mes(transacoes)` em `calculos.py` que retorne um dicionário no formato `{mês: saldo}`. Utilize `reduce` para acumular os valores. Dica: o atributo `.month` de um objeto `date` retorna o número do mês.

**Exercício 2.** Crie um filtro `entre_datas(inicio, fim)` em `filtros.py` que retorne uma função capaz de selecionar transações cuja data esteja dentro de um intervalo. Aplique o padrão de closure já estudado.

**Exercício 3.** Adicione uma sexta opção à CLI: "Filtrar por categoria". A opção deve solicitar o nome da categoria ao usuário e exibir todas as transações correspondentes, utilizando `filtros.por_categoria`.

### Nível 2 — Analisar e comparar

**Exercício 4.** A função `contar_por_categoria_recursivo` cria um novo dicionário a cada chamada recursiva. Escreva uma versão iterativa equivalente, usando um único dicionário e um laço `for`. Compare as duas implementações sob três aspectos: clareza, uso de memória e adequação a coleções grandes. Em qual situação você prefeririria cada uma?

**Exercício 5.** Implemente a função `maior_categoria_gasto(transacoes)`, que retorne a categoria com maior gasto total. Resolva utilizando apenas funções já existentes (composição), sem escrever novos laços ou recursões.

### Nível 3 — Estender e criar

**Exercício 6.** Crie um novo módulo `src/servicos/exportador.py` contendo a função `gerar_relatorio_texto(transacoes) -> str`. A função deve retornar o relatório completo como uma única string (sem imprimir nada). Mantenha a função pura — toda a impressão deve continuar a cargo da CLI.

**Exercício 7.** Implemente um sistema de "transações projetadas": dada uma lista de transações e uma função `projetor` que recebe uma transação e retorna outra, produza uma nova lista com a projeção aplicada a cada elemento. Use sua implementação para criar uma simulação que aumente em 10% todas as saídas, refletindo um cenário de inflação. Não modifique as transações originais.

---

## Critérios de avaliação

A avaliação do projeto considerará os seguintes aspectos:

| Critério | Peso |
| --- | --- |
| Projeto executa sem erros | 20% |
| Uso correto de `@dataclass(frozen=True)` para imutabilidade | 10% |
| Identificação e implementação de funções puras (mínimo de três) | 15% |
| Uso de `map`, `filter` e `reduce` em pelo menos um relatório | 15% |
| Implementação de pelo menos uma função recursiva | 10% |
| Implementação de pelo menos uma função de ordem superior | 10% |
| Organização correta em camadas (domínio, repositório, serviços, interface) | 10% |
| Uso adequado de venv e `requirements.txt` | 5% |
| Presença de `README.md` com instruções de execução | 5% |

---

## Considerações finais

O paradigma funcional não substitui os demais paradigmas, mas se soma ao repertório do desenvolvedor moderno. Linguagens como Python, JavaScript, Java e C# incorporam cada vez mais recursos funcionais — funções lambda, fluxos de dados, coleções imutáveis — porque os benefícios da abordagem são amplamente reconhecidos: código mais conciso, mais previsível e mais adequado à programação paralela e distribuída.

Dominar funções puras, ordem superior, imutabilidade e composição expande a capacidade de raciocinar sobre código. Mesmo em projetos predominantemente orientados a objetos ou imperativos, essas ideias ajudam a escrever funções mais focadas, separar responsabilidades com mais clareza e reduzir a quantidade de estado mutável — três objetivos universais da boa engenharia de software.

O projeto construído neste material é apenas o ponto de partida. As ideias aqui apresentadas podem ser aplicadas a problemas muito mais complexos: análise de dados, processamento de eventos, sistemas distribuídos, jogos com lógica reativa. O importante é incorporar o hábito de pensar em transformações em vez de mutações, em pipelines em vez de loops, em composição em vez de hierarquias rígidas.
