nome_produto= input("Digite o nome do produto: ")

valor_produto= float(input("Digite o valor do produto: "))

produto_desconto= valor_produto * 0.10

produto_com_desconto = valor_produto - produto_desconto

print("O nome do produto é", nome_produto)

print("O valor do produto com desconto é: ", produto_desconto)