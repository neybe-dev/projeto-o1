pedidos = []

def cadastrar():
    try:
        nome = input("Nome do produto: ")
        valor = float(input("Valor: "))
        pedidos.append({"nome": nome,  "valor": valor})
    except:
        print("Erro: digite um valor válido!")

def listar():
    if len(pedidos) == 0:
        print("Nenhum pedido cadastrado.")
    else:
        for p in pedidos:
            print(f"{p['nome']} - R%{p['valor']}")

def total():
    soma = 0 
    for p in pedidos:
        soma += p["valor"]
    print(f"Total: R${soma}")

def salvar():
    with open("pedidos. txt" , "w") as arquivo:
        for p in pedidos:
            arquivo.write(f"{p['nome']}, {p['valor']}\n")
    print("Dados salvos!")

def carregar():
    try:
        with open("pedidos.txt" , "r") as arquivo:
            for linha in arquivo:
                nome, valor = linha. strip().split(",")
        print("Dados carregados!")
    except:
        print("Arquivos não encontrado.")




while True:
    print("\n1 - Casatrar")
    print("2 - Listar")
    print("3 - Total")
    print("5 - carregar")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        total()
    elif opcao == "4":
        salvar()
    elif opcao == "5":
        carregar()
    elif opcao == "0":
        print("Saindo..")
        break
    else:
        print("Opção invalida!")
        



