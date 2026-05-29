# Arquitetura

O DataBridge e organizado como um pequeno pipeline de validacao.

1. Linhas CSV sao carregadas como dicionarios.
2. Um `Schema` descreve campos obrigatorios e unicos.
3. `validate_rows` inspeciona as linhas e retorna um `ValidationResult`.
4. `build_markdown_report` transforma o resultado em um relatorio legivel.

Os modulos sao independentes para permitir novos adaptadores sem alterar a logica de validacao.

## Fronteiras

- Adaptadores de entrada leem arquivos.
- Normalizadores padronizam valores.
- Validadores decidem se as linhas sao aceitaveis.
- Reporters formatam resultados para pessoas e logs de CI.

## Tratamento de Falhas

A validacao nao para no primeiro problema. Ela coleta todos os erros por linha para que a migracao possa ser planejada em lotes.
