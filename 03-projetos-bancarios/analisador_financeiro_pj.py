def converter_valor(mensagem):
    while True:
        try:
            valor = input(mensagem)
            valor = valor.replace(".", "")
            valor = valor.replace(",", ".")
            return float(valor)

        except ValueError:
            print("Valor inválido! Digite novamente usando números.")


def formatar_reais(valor):
    valor_formatado = f"{valor:,.2f}"
    valor_formatado = valor_formatado.replace(",", "X")
    valor_formatado = valor_formatado.replace(".", ",")
    valor_formatado = valor_formatado.replace("X", ".")
    return f"R$ {valor_formatado}"


def formatar_percentual(valor):
    return f"{valor:.2f}".replace(".", ",") + "%"


print("=" * 55)
print("             ANALISADOR FINANCEIRO PJ")
print("       Sistema de análise financeira empresarial")
print("=" * 55)


# IDENTIFICAÇÃO DA EMPRESA

empresa = input("\nDigite o nome da empresa: ")
exercicio = input("Informe o exercício fiscal analisado: ")

print("\nEmpresa:", empresa)
print("Exercício fiscal:", exercicio)


# FATURAMENTO

print("\n--- FATURAMENTO DA EMPRESA ---")

faturamento_fiscal = converter_valor(
    "Informe o faturamento fiscal anual: R$ "
)

faturamento_ultimos_12_meses = converter_valor(
    "Informe o faturamento acumulado dos últimos 12 meses: R$ "
)

print("Faturamento fiscal:", formatar_reais(faturamento_fiscal))
print("Faturamento dos últimos 12 meses:",
      formatar_reais(faturamento_ultimos_12_meses))


if faturamento_fiscal > 0:
    variacao_faturamento = (
        (faturamento_ultimos_12_meses - faturamento_fiscal)
        / faturamento_fiscal
    ) * 100
else:
    variacao_faturamento = None


# RESULTADO OPERACIONAL

print("\n--- RESULTADO OPERACIONAL ---")

despesas_operacionais = converter_valor(
    "Informe as despesas operacionais anuais: R$ "
)

resultado_operacional = faturamento_fiscal - despesas_operacionais

if faturamento_fiscal > 0:
    margem_operacional = (
        resultado_operacional / faturamento_fiscal
    ) * 100
else:
    margem_operacional = None


print("Despesas operacionais:",
      formatar_reais(despesas_operacionais))

print("Resultado operacional:",
      formatar_reais(resultado_operacional))

if margem_operacional is not None:
    print("Margem operacional:",
          formatar_percentual(margem_operacional))


# ENDIVIDAMENTO

print("\n--- ANÁLISE DE ENDIVIDAMENTO ---")

saldo_devedor_bacen = converter_valor(
    "Informe o saldo devedor total registrado no BACEN: R$ "
)

if faturamento_fiscal > 0:
    alavancagem_bacen = (
        saldo_devedor_bacen / faturamento_fiscal
    ) * 100
else:
    alavancagem_bacen = None


print("Saldo devedor total no BACEN:",
      formatar_reais(saldo_devedor_bacen))

if alavancagem_bacen is not None:
    print("Alavancagem financeira:",
          formatar_percentual(alavancagem_bacen))


# RELATÓRIO INTERPRETATIVO

print("\n")
print("=" * 55)
print("             RELATÓRIO FINANCEIRO")
print("=" * 55)

print("\nEMPRESA:", empresa)
print("EXERCÍCIO ANALISADO:", exercicio)


# 1. INTERPRETAÇÃO DO FATURAMENTO

print("\n1. ANÁLISE DO FATURAMENTO")

if variacao_faturamento is not None:
    if variacao_faturamento > 0:
        print(
            "O faturamento dos últimos 12 meses está "
            + formatar_percentual(variacao_faturamento)
            + " acima do faturamento fiscal informado."
        )
    elif variacao_faturamento < 0:
        print(
            "O faturamento dos últimos 12 meses está "
            + formatar_percentual(abs(variacao_faturamento))
            + " abaixo do faturamento fiscal informado."
        )
    else:
        print("Os dois valores de faturamento são iguais.")

    print(
        "Essa diferença merece investigação, considerando "
        "os períodos comparados e possíveis efeitos de sazonalidade."
    )
else:
    print("Não foi possível comparar os faturamentos, "
          "pois o faturamento fiscal é zero.")


# 2. INTERPRETAÇÃO DO RESULTADO OPERACIONAL

print("\n2. ANÁLISE DO RESULTADO OPERACIONAL")

if resultado_operacional > 0:
    print(
        "A empresa apresentou resultado operacional positivo de "
        + formatar_reais(resultado_operacional) + "."
    )
    print(
        "Na prática, isso significa que o faturamento informado "
        "foi suficiente para cobrir as despesas operacionais "
        "informadas, gerando um resultado positivo."
    )
elif resultado_operacional == 0:
    print(
        "A empresa apresentou resultado operacional nulo. "
        "O faturamento informado foi exatamente igual "
        "às despesas operacionais informadas."
    )
else:
    print(
        "A empresa apresentou resultado operacional negativo de "
        + formatar_reais(abs(resultado_operacional)) + "."
    )
    print(
        "Na prática, as despesas operacionais informadas "
        "superaram o faturamento fiscal."
    )


# 3. INTERPRETAÇÃO DA MARGEM

print("\n3. ANÁLISE DA MARGEM OPERACIONAL")

if margem_operacional is not None:
    if margem_operacional > 0:
        print(
            "A margem operacional é de "
            + formatar_percentual(margem_operacional) + "."
        )
        print(
            "Isso significa que, a cada R$ 100,00 faturados, "
            "aproximadamente "
            + formatar_reais(margem_operacional)
            + " permanecem como resultado operacional, "
            "após as despesas informadas."
        )
    elif margem_operacional == 0:
        print(
            "A margem operacional é de 0%. "
            "Não houve resultado operacional positivo "
            "nem negativo."
        )
    else:
        print(
            "A margem operacional é negativa: "
            + formatar_percentual(margem_operacional) + "."
        )
        print(
            "Isso significa que as despesas operacionais "
            "superaram o faturamento informado."
        )

    print(
        "A análise considera somente as despesas informadas "
        "e não representa necessariamente o lucro líquido "
        "ou o caixa disponível da empresa."
    )
else:
    print("Não foi possível calcular a margem operacional.")


# 4. INTERPRETAÇÃO DA ALAVANCAGEM

print("\n4. ANÁLISE DA ALAVANCAGEM FINANCEIRA")

if alavancagem_bacen is not None:
    print(
        "O saldo devedor registrado no BACEN representa "
        + formatar_percentual(alavancagem_bacen)
        + " do faturamento fiscal anual."
    )
    print(
        "Na prática, para cada R$ 100,00 de faturamento fiscal, "
        "a empresa possui "
        + formatar_reais(alavancagem_bacen)
        + " de saldo devedor bancário."
    )

    if alavancagem_bacen > 30:
        print(
            "O indicador ultrapassa o parâmetro de referência "
            "de 30% utilizado nesta pré-análise."
        )
        print(
            "É importante investigar a composição das dívidas, "
            "os prazos de vencimento e a capacidade de geração "
            "de caixa da empresa."
        )
    else:
        print(
            "O indicador não ultrapassa o parâmetro de referência "
            "de 30% utilizado nesta pré-análise."
        )
else:
    print("Não foi possível calcular a alavancagem financeira.")


# 5. CONCLUSÃO PRELIMINAR

print("\n")
print("=" * 55)
print("             CONCLUSÃO PRELIMINAR")
print("=" * 55)

if resultado_operacional > 0:
    print("A empresa apresenta resultado operacional positivo.")
elif resultado_operacional == 0:
    print("A empresa apresenta resultado operacional nulo.")
else:
    print("A empresa apresenta resultado operacional negativo.")

if margem_operacional is not None:
    if margem_operacional > 0:
        print(
            "A margem operacional é positiva, indicando "
            "resultado após as despesas operacionais informadas."
        )
    else:
        print("A margem operacional não apresenta resultado positivo.")

if alavancagem_bacen is not None:
    if alavancagem_bacen > 30:
        print(
            "O endividamento bancário supera o parâmetro "
            "de referência adotado."
        )
    else:
        print(
            "O endividamento bancário não supera o parâmetro "
            "de referência adotado."
        )

print(
    "\nOs indicadores devem ser avaliados em conjunto. "
    "Esta análise não permite, isoladamente, concluir "
    "sobre a capacidade de pagamento ou aprovar crédito."
)


# 6. PONTOS A INVESTIGAR NA VISITA

print("\n")
print("=" * 55)
print("          PONTOS A INVESTIGAR NA VISITA")
print("=" * 55)

print("\n1. Qual é a composição atual do endividamento bancário?")
print("2. Quais são os prazos e vencimentos das operações?")
print("3. Existem dívidas tributárias ou outros passivos relevantes?")
print("4. Como está a geração de caixa da atividade?")
print("5. A diferença entre os faturamentos tem relação com "
      "sazonalidade ou mudanças na operação?")
print("6. Existem investimentos ou despesas extraordinárias "
      "que impactaram os resultados?")


# AVISO FINAL

print("\n")
print("=" * 55)
print("ATENÇÃO: ESTA É UMA PRÉ-ANÁLISE FINANCEIRA.")
print("Os parâmetros utilizados são referenciais.")
print("Não representa classificação oficial de risco.")
print("=" * 55)
