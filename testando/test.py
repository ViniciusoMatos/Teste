valor_arrecadado = float(input("Digite quanto foi arrecadado:"))

gasto = float(input("Digite quanto foi gasto:"))

imposto = valor_arrecadado * 0.1

lucro = valor_arrecadado - gasto - imposto

print("seu lucro é de", round(lucro, 1)) 

