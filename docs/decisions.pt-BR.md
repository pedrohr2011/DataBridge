# Decisoes de Engenharia

## Biblioteca padrao primeiro

A primeira release publica usa a biblioteca padrao do Python para reduzir atrito de instalacao para recrutadores. A estrutura deixa pontos claros para evoluir com Pandas, FastAPI, SQLAlchemy e PostgreSQL.

## Relatorios antes de inserts

O projeto prioriza relatorios de qualidade antes de escrita no banco. Isso reflete migracoes reais, em que entender a qualidade dos dados e mais seguro do que inserir registros ruins em tabelas de producao.
