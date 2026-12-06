# Projeto 01 — Exercícios de lógica de programação

Esta pasta reúne exercícios desenvolvidos durante meus estudos de lógica de programação com Portugol e Visualg.

## 1. Contagem regressiva

O algoritmo solicita um número inteiro, valida se está entre 0 e 10 e realiza uma contagem regressiva de 10 até 0.

**Conceitos praticados:**
- Variáveis e tipos de dados.
- Entrada e saída de informações.
- Estruturas condicionais.
- Estrutura de repetição `Enquanto`.
- Operadores relacionais e lógicos.
- Validação de dados.

Arquivo: `contagem-regressiva.alg`.

## 2. Sequência de Fibonacci

A sequência de Fibonacci é formada pela soma dos dois termos anteriores para gerar o próximo termo. Neste exercício, o usuário informa quantos números deseja visualizar, e o algoritmo apresenta a sequência na horizontal.

Exemplo dos dez primeiros termos:

`0 1 1 2 3 5 8 13 21 34`

Foram desenvolvidas duas versões do mesmo algoritmo:

- **[fibonacci-enquanto.alg](fibonacci-enquanto.alg):** utiliza a estrutura `Enquanto`. O contador é iniciado antes da repetição, a condição é verificada a cada ciclo e o contador é incrementado manualmente.
- **[fibonacci-para.alg](fibonacci-para.alg):** utiliza a estrutura `Para`. O contador, o valor inicial e o limite são definidos no próprio comando, e o incremento é automático.

### Diferença entre Enquanto e Para

| Enquanto | Para |
|---|---|
| É controlado por uma condição lógica. | É controlado por um contador com início e limite definidos. |
| O contador precisa ser inicializado e incrementado manualmente, quando utilizado. | O controle do contador é feito automaticamente pela estrutura. |
| É útil quando não sabemos previamente quantas repetições serão necessárias. | É conveniente quando sabemos quantas vezes queremos repetir os comandos. |

As duas estruturas produzem o mesmo resultado neste exercício. A lógica matemática da sequência Fibonacci permanece igual; o que muda é a forma de controlar a repetição.

**Conceitos praticados:**
- Declaração e atualização de variáveis.
- Operações matemáticas.
- Contadores.
- Estruturas de repetição `Enquanto` e `Para`.
- Exibição de resultados na horizontal com `Escreva`.

## Tecnologias utilizadas

- Portugol
- Visualg
- GitHub

## Aprendizados

Os exercícios ajudam a desenvolver o raciocínio lógico, compreender o funcionamento das estruturas de repetição e perceber que um mesmo problema pode ser resolvido com diferentes estruturas de controle.
