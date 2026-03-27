# AI Dashboard Spec Agent

Projeto Python inicial para um agente que converte uma necessidade de negocio em uma especificacao de dashboard.

## Objetivo

O projeto recebe uma descricao textual de uma necessidade de negocio e retorna uma especificacao estruturada contendo:

- titulo do dashboard
- objetivo
- publico-alvo
- KPIs
- filtros recomendados
- visualizacoes sugeridas
- observacoes

## Estrutura

```
ai-dashboard-spec-agent/
	docs/
	examples/
		input_business_need.json
		output_dashboard_spec.json
	src/
		dashboard_spec_agent/
			__init__.py
			cli.py
			generator.py
			models.py
		main.py
	tests/
		test_main.py
	requirements.txt
	README.md
```

## Como executar

1. Crie e ative um ambiente virtual (recomendado).
2. Instale dependencias:

```bash
pip install -r requirements.txt
```

3. Rode o agente com uma necessidade de negocio:

```bash
python src/main.py "Preciso acompanhar vendas mensais por regiao e categoria, com foco em margem e ticket medio."
```

## Exemplo simples de entrada e saida

Entrada exemplo em `examples/input_business_need.json`.

Saida exemplo em `examples/output_dashboard_spec.json`.

Para executar usando o exemplo:

```bash
python src/main.py --input-file examples/input_business_need.json
```

## Testes

```bash
python -m unittest discover -s tests -p "test_*.py"
```

## Proximos passos sugeridos

- adicionar validacao semantica da necessidade
- integrar com modelo de linguagem para enriquecimento da especificacao
- exportar especificacao para formatos adicionais (YAML, markdown)
- criar API HTTP para consumo por outras aplicacoes
