estoque = []
produto = {}


iniciar = input('Deseja iniciar? [S/N] ')
while iniciar.upper() == "S":
    print("-"*30)
    print('digite 1 para adicionar itens ao estoque') 
    print('digite 2 para editar um produto') 
    print('digite 3 para remover itens do estoque') 
    print('digite 4 para ver o estoque ou finalizar dia') 
    açao = int(input("O que deseja fazer? "))
    print("-"*30)
    
    if açao == 1:
        nome_produto = input("Digite o nome do produto ").capitalize()
        qtd_produto = int(input("Digite a quantidade do produto "))
        preco_produto = float(input("Digite a preco do produto "))
        produto = {
            "nome":nome_produto,
            "quantidade":qtd_produto,
            "preco": preco_produto
        }
        estoque.append(produto)
        print("Estoque atualizado")
    
    elif açao == 2:
        ediçao = input("Deseja editar a quantidade ou o preço? ").capitalize()
        if ediçao == "Preço" :
            print(estoque)
            prdt_altrd = input("Qual o nome produto que voce quer alterar? ").capitalize()
            for item in estoque:
                if item["nome"] == prdt_altrd:
                    alteraçao_prc = float(input("Qual o novo preço? "))
                    item["preco"] = alteraçao_prc
                    print("Estoque atualizado")
            
        elif ediçao == "Quantidade":
            print(estoque)
            prdt_altrd = input("Qual o nome produto que voce quer alterar? ").capitalize()
            for item in estoque:
                if item["nome"] == prdt_altrd:
                    alteraçao_qnt = int(input("Qual a nova quantidade? "))
                    item["quantidade"] = alteraçao_qnt
                    print("Estoque atualizado")    
        
    elif açao == 3:
        print(estoque)
        posiçao = int(input("Qual a posiçao do item que deseja remover"))                    
        estoque.pop(posiçao)
        print("estoque atualizado")
    
    elif açao == 4:
        decisao = input("Deseja conferir ou finalizar? ").capitalize()
        if decisao == "Conferir":
            print(estoque)
        else: 
            print = "Obrigado por utilizar 'Estoque V2'"
            break