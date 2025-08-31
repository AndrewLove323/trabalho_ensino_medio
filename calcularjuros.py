valor_prinipal = float (input("digite o valor principal (R$): "))
taxa_de_juros = float(input("Digite a taxa de juros anual (%): "))
numero_de_anos = float(input("digite o numero de anos: "))

juros = valor_prinipal * (taxa_de_juros / 100) * numero_de_anos

montante = valor_prinipal + juros

print(f"O montante total após {numero_de_anos} anos é R${montante:.2f}")
print(f"os juros acumulados nese periodo são R$ {juros:.2f}")