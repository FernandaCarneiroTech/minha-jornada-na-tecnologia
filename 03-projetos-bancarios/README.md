# Analisador Financeiro PJ

Projeto desenvolvido em Python para praticar programação e aplicar conceitos de análise financeira empresarial em um cenário fictício inspirado em situações do contexto bancário.

A ferramenta recebe alguns dados financeiros de uma empresa, calcula indicadores básicos e gera um relatório interpretativo que pode apoiar uma análise preliminar e orientar perguntas durante uma visita empresarial.

> **Importante:** este projeto é educacional. Não substitui sistemas oficiais de análise de crédito, não realiza classificação de risco e não deve ser utilizado isoladamente para decisões de concessão de crédito.

## Objetivos

- Praticar lógica de programação com Python.
- Transformar dados financeiros em indicadores.
- Exercitar a interpretação dos resultados em linguagem de negócio.
- Demonstrar como conhecimentos do setor bancário podem ser aplicados no desenvolvimento de soluções tecnológicas.

## Funcionalidades

O programa solicita:
- Nome da empresa e exercício fiscal analisado.
- Faturamento fiscal anual.
- Faturamento acumulado dos últimos 12 meses.
- Despesas operacionais anuais.
- Saldo devedor total registrado no BACEN.

Com essas informações, calcula e apresenta:

| Indicador | Como é calculado |
|---|---|
| Variação entre faturamentos | Comparação percentual entre o faturamento dos últimos 12 meses e o faturamento fiscal informado |
| Resultado operacional | Faturamento fiscal anual − despesas operacionais anuais |
| Margem operacional | Resultado operacional ÷ faturamento fiscal anual × 100 |
| Alavancagem financeira | Saldo devedor total no BACEN ÷ faturamento fiscal anual × 100 |

O relatório também:
- Explica os indicadores em linguagem prática.
- Apresenta uma conclusão preliminar baseada nos resultados.
- Sugere pontos que podem ser investigados durante uma visita à empresa.
- Formata valores monetários no padrão brasileiro.

## Parâmetros e cuidados de interpretação

- O percentual de **30% para alavancagem** é um parâmetro de referência adotado neste projeto, com base em experiência prática relatada pela autora. Não representa norma oficial da CAIXA nem regra universal de mercado.
- A comparação entre faturamento fiscal e faturamento dos últimos 12 meses exige atenção aos períodos considerados e à sazonalidade. Uma diferença percentual, por si só, não comprova crescimento ou queda sustentável.
- O resultado e a margem operacional consideram apenas as despesas informadas no programa. Não devem ser interpretados automaticamente como lucro líquido, EBITDA ou caixa disponível.
- A alavancagem utiliza o saldo devedor total informado no BACEN em relação ao faturamento fiscal anual. Não representa o valor das parcelas ou o comprometimento mensal da receita.

## Tecnologias e conceitos praticados

- Python 3
- Variáveis e tipos numéricos
- Funções
- Entrada e saída de dados
- Tratamento de erros com `try/except`
- Estruturas condicionais (`if/elif/else`)
- Operações matemáticas
- Formatação de números e textos

O projeto utiliza apenas recursos nativos do Python; não exige bibliotecas externas.

## Como executar

1. Instale o Python 3.
2. Faça o download ou clone este repositório.
3. Abra a pasta do projeto no PyCharm ou em outro editor.
4. Execute o arquivo:

```bash
python analisador_financeiro_pj.py
```

O programa solicitará os dados pelo terminal. Para testar, utilize somente dados fictícios.

## Exemplo de teste

Dados fictícios utilizados durante o desenvolvimento:

| Informação | Valor |
|---|---:|
| Empresa | Alfa |
| Exercício fiscal | 2025 |
| Faturamento fiscal | R$ 900.000,00 |
| Faturamento dos últimos 12 meses | R$ 1.100.000,00 |
| Despesas operacionais | R$ 700.000,00 |
| Saldo devedor BACEN | R$ 350.000,00 |

Resultados esperados:
- Variação entre faturamentos: **22,22%**
- Resultado operacional: **R$ 200.000,00**
- Margem operacional: **22,22%**
- Alavancagem financeira: **38,89%**

## Estrutura do projeto

```text
03-projetos-bancarios/
└── analisador_financeiro_pj.py
```

## Próximas evoluções

- Cruzar os indicadores para gerar interpretações mais contextualizadas.
- Melhorar a validação dos dados de entrada.
- Organizar o relatório para facilitar sua leitura e apresentação.
- Evoluir a solução conforme novos conhecimentos de Python e análise de dados forem estudados.

## Observação sobre os dados

Todos os testes e exemplos deste repositório devem utilizar dados fictícios ou públicos. Não inserir dados de clientes, informações internas, documentos confidenciais ou dados de sistemas corporativos.

---

Projeto de portfólio em desenvolvimento como parte da jornada de aprendizado em programação, ciência de dados e tecnologia.
