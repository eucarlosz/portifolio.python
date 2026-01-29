print("=== ORÇAMENTO DE ALUGUEL - IMOBILIÁRIA R.M ===")

# Escolha do imóvel
print("1 - Apartamento")
print("2 - Casa")
print("3 - Estúdio")

opcao = int(input("Escolha o tipo de imóvel: "))

if opcao == 1:
    tipo = "Apartamento"
    aluguel = 700

elif opcao == 2:
    tipo = "Casa"
    aluguel = 900

elif opcao == 3:
    tipo = "Estúdio"
    aluguel = 1200

else:
    print("Opção inválida")
    exit()

# Quantidade de quartos
quartos = int(input("Quantidade de quartos: "))

if tipo == "Apartamento" and quartos == 2:
    aluguel = aluguel + 200

elif tipo == "Casa" and quartos == 2:
    aluguel = aluguel + 250

# Garagem ou estacionamento
if tipo == "Apartamento" or tipo == "Casa":
    garagem = input("Deseja vaga de garagem? (s/n): ")

    if garagem == "s":
        aluguel = aluguel + 300

elif tipo == "Estúdio":
    vagas = int(input("Quantidade de vagas de estacionamento: "))

    if vagas >= 2:
        aluguel = aluguel + 250
        aluguel = aluguel + (vagas - 2) * 60

# Desconto para apartamento
if tipo == "Apartamento":
    criancas = input("Possui crianças? (s/n): ")

    if criancas == "n":
        aluguel = aluguel - (aluguel * 0.05)

# Contrato
contrato = 2000
parcelas = int(input("Parcelar contrato em até 5 vezes: "))

if parcelas > 5:
    parcelas = 5

valor_parcela = contrato / parcelas

# Resultado final
print("\n=== RESUMO DO ORÇAMENTO ===")
print("Tipo do imóvel:", tipo)
print("Aluguel mensal: R$", aluguel)
print("Contrato: R$", contrato)
print("Parcelas:", parcelas, "x de R$", valor_parcela)

# Criando arquivo CSV com write()
arquivo = open("orcamento_aluguel.csv", "w")

arquivo.write("Parcela,Valor do Aluguel\n")

for i in range(1, 13):
    arquivo.write(str(i) + "," + str(aluguel) + "\n")

arquivo.close()

print("\nArquivo 'orcamento_aluguel.csv' criado com sucesso!")
