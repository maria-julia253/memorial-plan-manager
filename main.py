import pandas as pd

dependentes = []
totalTaxas = 0

while True:

    nome = input("Digite o nome (ou 'sair' para encerrar): ")

    if nome.lower() == "sair":
        break

    parentesco = input("Informe o grau de parentesco: ")

    idade = int(input("Digite a idade: "))

    if idade <= 0:
        print("Valor inválido! Tente novamente.")
        continue

    if idade <= 64:
        taxa = 5.00
    else:
        taxa = 15.00

    cidade = input("Digite a cidade: ")

    nomePlano = input("Informe o nome do plano: ")

    if nomePlano.lower() == "familiar":
        mensalidadeBase = 74.90

    elif nomePlano.lower() == "individual":
        mensalidadeBase = 49.90

    else:
        print("Nome inválido! Tente de novo.")
        continue

    totalTaxas += taxa

    dependentes.append({
        'nome': nome,
        'idade': idade,
        'parentesco': parentesco,
        'cidade': cidade,
        'taxa': taxa,
        'nomePlano': nomePlano
    })

if dependentes:

    mensalidade = mensalidadeBase + totalTaxas

    df = pd.DataFrame(dependentes)

    print("\n--- RELATÓRIO DE DEPENDENTES DO PLANO ---")
    print(df)

    print("\nTotal das taxas: R$", round(totalTaxas, 2))
    print("Mensalidade-base: R$", mensalidadeBase)
    print("Mensalidade final: R$", round(mensalidade, 2))

else:
    print("Nenhum dependente cadastrado.")
    print("Sua mensalidade será de R$ 49,90.")