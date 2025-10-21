soma = 0
produtos_caros = 0
menor_preco = None
produto_mais_barato = None

while True:

    nome_produto = input("Digite o nome do produto:  ")
    preco = float(input("Digite o preco do produto:  "))
    soma += preco
    continuar = input("Deseja continuar (S) Sim (N) Não  ").lower()
    if preco > 1000:
        produtos_caros += 1

    if menor_preco is None or menor_preco > preco:
        produto_mais_barato = nome_produto
        menor_preco = preco

    if continuar == "n":
        break

if produtos_caros == 0:
    print("Nenhum produto tem valor superior a 1000 reais!")
else:
    print(f"{produtos_caros} produto(s) superaram o valor de 1000 reais!")

print(f"O preço total a ser pago é R${soma:.2f}")
print(f"O produto mais barato é {produto_mais_barato} e seu valor é R${menor_preco:.2f}")