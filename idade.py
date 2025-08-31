idade = int (input("digite sua idade: "))

if idade >= 0 and idade <= 11:
    print("criança")

elif idade >=12 and idade <=17:
    print("Adolescente")

elif idade >=18 and idade <=24:
    print("jovem")

elif idade >=25 and idade <=40:
    print("adulto")

elif idade >=41 and idade <=60:
    print("meia idade")

elif idade >61:
    print("idoso")
