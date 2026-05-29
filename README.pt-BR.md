# DataBridge

DataBridge valida, limpa e prepara dados baguncados de planilhas para migracoes em PostgreSQL ou Supabase.

## Problema

Muitos sistemas operacionais comecam em Excel: clientes duplicados, status inconsistentes, campos obrigatorios vazios e telefones em varios formatos. O DataBridge cria uma etapa repetivel de qualidade antes dos dados chegarem ao banco.

## Fluxo de Demonstracao

```bash
python -m databridge.cli examples/customers.csv --report report.md
```

O comando le um CSV, valida contra o schema padrao de clientes e gera um relatorio Markdown de qualidade dos dados.

## Arquitetura

- `schema.py` define regras de campos.
- `normalizers.py` padroniza campos comuns de negocio.
- `validator.py` verifica obrigatoriedade e unicidade.
- `reporter.py` transforma resultados em Markdown facil de investigar.
- `cli.py` oferece um fluxo local pratico.

## Stack

Python 3.14, biblioteca padrao, unittest, fixtures CSV e uma estrutura pronta para evoluir com Pandas, FastAPI, SQLAlchemy e PostgreSQL.

## Como Rodar

```bash
cd DataBridge
python -m unittest discover -s tests -v
```

## O Que Este Projeto Demonstra

- Limpeza e validacao de dados
- Pensamento de migracao para planilhas legadas
- Preparacao de dados para SQL/Supabase
- Modulos Python pequenos e testaveis
- Documentacao tecnica para trabalho de dados orientado a negocio

## Roadmap

- Adicionar suporte a XLSX.
- Adicionar adaptadores de insert em PostgreSQL.
- Adicionar schemas configuraveis.
- Adicionar endpoint FastAPI para upload.

Veja tambem: [README em ingles](README.md).
