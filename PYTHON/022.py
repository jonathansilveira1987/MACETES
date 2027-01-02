# Solicita ao usuário o faturamento (pode vir no formato "R$ 45.000,00")
fat = input("Digite o faturamento:")

# Remove o símbolo de moeda e os separadores de milhar
# Substitui a vírgula por ponto para permitir a conversão para número
fat = fat.replace("R$", "").replace(".", "").replace(",", ".")

# Converte o valor tratado para número decimal (float)
fat_numerico = float(fat)

# Percentual de imposto (15%)
perc_imposto = 0.15

# Calcula o valor do imposto com base no faturamento
imposto = fat_numerico * perc_imposto

# Exibe o imposto pago formatado em reais
print(f"Imposto pago: R${imposto:,.2f}")