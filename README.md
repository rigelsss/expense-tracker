# Expense Tracker

Controle de despesas de linha de comando, feito em Python. Você registra, altera, apaga e lista despesas pelo terminal, e vê o total geral ou o de um mês. As despesas ficam salvas num arquivo JSON, então continuam lá entre uma execução e outra.

## Funcionalidades

- Adicionar, atualizar e apagar despesas
- Listar todas as despesas numa tabela
- Ver o total de todas as despesas, ou só o de um mês do ano atual
- Os dados ficam em `despesas.json`, criado automaticamente na primeira vez que uma despesa é salva
- Mensagens de erro claras para valores inválidos, IDs inexistentes, mês inválido e arquivo de dados danificado
- Testes automatizados com `pytest`

## Requisitos

- Python 3.12 ou mais recente
- `pytest`, usado apenas para rodar os testes

## Instalação

1. Clone o repositório e entre na pasta:

   ```bash
   git clone https://github.com/rigelsss/expense-tracker
   cd expense-tracker
   ```

2. Crie e ative um ambiente virtual:

   ```bash
   # Windows (PowerShell)
   py -m venv venv
   venv\Scripts\Activate.ps1

   # Linux / macOS
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Instale as dependências:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Como usar

Todos os comandos seguem o formato `py expense_tracker.py <comando> [opções]` (no Linux/macOS, `python3` no lugar de `py`).

| Comando | O que faz |
|---|---|
| `add --description "<descrição>" --amount <valor>` | adiciona uma despesa com a data de hoje |
| `list` | lista todas as despesas |
| `update --id <id> [--description "<descrição>"] [--amount <valor>]` | altera a descrição, o valor ou os dois |
| `delete --id <id>` | apaga uma despesa |
| `summary` | mostra o total de todas as despesas |
| `summary --month <1-12>` | mostra o total de um mês do ano atual |

O valor é digitado com ponto: `10.50`. Para ver a ajuda, use `py expense_tracker.py --help`.

Exemplo de uso:

```
> py expense_tracker.py add --description "Almoço" --amount 20
Despesa adicionada com sucesso (ID: 1)

> py expense_tracker.py add --description "Jantar" --amount 10.50
Despesa adicionada com sucesso (ID: 2)

> py expense_tracker.py list
ID   Data         Descrição                   Valor
1    22/12/2026   Almoço                   R$ 20,00
2    22/12/2026   Jantar                   R$ 10,50

> py expense_tracker.py summary
Total de despesas: R$ 30,50

> py expense_tracker.py summary --month 12
Total de despesas de dezembro: R$ 30,50

> py expense_tracker.py update --id 1 --amount 25
Despesa atualizada com sucesso (ID: 1)

> py expense_tracker.py delete --id 2
Despesa removida com sucesso (ID: 2)

> py expense_tracker.py delete --id 7
Erro: despesa 7 não encontrada.
```

Sem despesas, o `list` mostra `Nenhuma despesa cadastrada.` e o `summary` mostra `Total de despesas: R$ 0,00`.

## Mensagens de erro

| Situação | Mensagem |
|---|---|
| valor zero, negativo ou menor que um centavo | `Erro: o valor precisa ser maior que zero.` |
| valor que não é um número comum (`nan`, `inf`) | `Erro: o valor precisa ser um número válido.` |
| descrição vazia | `Erro: a descrição não pode ficar vazia.` |
| ID que não existe | `Erro: despesa 7 não encontrada.` |
| `update` sem nada para alterar | `Erro: informe --description ou --amount.` |
| mês fora de 1 a 12 | `Erro: o mês precisa estar entre 1 e 12.` |
| `despesas.json` que não é JSON válido | `Erro: despesas.json está corrompido.` |
| `despesas.json` com estrutura errada | `Erro: despesas.json está com formato inválido.` |

Nesses casos o programa termina com código de saída 1. Comando inexistente, opção faltando e texto no lugar de número são tratados pelo `argparse`, que mostra o uso do comando e termina com código 2.

## Testes

```bash
python -m pytest
```

## Formato dos dados

O `despesas.json` guarda uma lista de despesas, e cada despesa tem estes campos:

| Campo | Descrição |
|---|---|
| `id` | número da despesa |
| `date` | data do registro (ISO 8601, `aaaa-mm-dd`) |
| `description` | descrição curta |
| `amount` | valor em centavos, como número inteiro (`1050` = R$ 10,50) |

## Organização do código

| Arquivo | Responsabilidade |
|---|---|
| `expense_tracker.py` | lê o comando do terminal e mostra as mensagens ao usuário |
| `operacoes.py` | as ações sobre as despesas: adicionar, listar, atualizar, apagar e somar |
| `armazenamento.py` | lê e grava as despesas no `despesas.json` e confere o formato do arquivo |
| `tests/` | testes automatizados |

## Decisões

- **Valores guardados em centavos.** Números de ponto flutuante não representam exatamente a maioria dos valores com centavos (`0.1 + 0.2` dá `0.30000000000000004`). Com inteiros, as somas são exatas; a conversão para reais acontece só na hora de mostrar.
- **Datas em ISO 8601 no arquivo e em formato brasileiro na tela.** O arquivo usa um formato padrão que qualquer programa entende; a listagem mostra `dd/mm/aaaa`.
- **Descrições longas são cortadas só na tabela.** Com mais de 20 caracteres, o `list` mostra os 17 primeiros e `...`, para manter as colunas alinhadas. O arquivo guarda o texto completo.
- **Arquivo danificado interrompe o programa.** O programa mostra um erro e para, sem gravar nada, para que os dados possam ser recuperados à mão.

## Tecnologias

- Python 3.12
- Módulos `argparse`, `json`, `sys` e `datetime` da biblioteca padrão
- `pytest`

## Sobre o projeto

Projeto proposto pelo roadmap.sh: https://roadmap.sh/projects/expense-tracker
