from pymongo import MongoClient,DESCENDING

cliente = MongoClient("mongodb://localhost:27017/")
db = cliente["mercado"]
colecao = db["mercadoria"]

produtos = [
    {
        "_id":1,
        "nome":"Esponjas Philipe",
        "preço": 3.99,
        "lucro": 59.99,
        "categoria":"limpeza",
        "quantidade": 39
    },
    {
        "_id":2,
        "nome":"Pão quentinho",
        "preço": 5.99,
        "lucro": 199.99,
        "categoria":"padaria",
        "quantidade": 187
    },
    {
        "_id":3,
        "nome":"Mr.Wickles",
        "preço": 15.00,
        "lucro": 270.87,
        "categoria":"lanche",
        "quantidade": 150
    },
    {
        "_id":4,
        "nome":"Juniors Ben",
        "preço": 3.50,
        "lucro": 38.99,
        "categoria":"doces",
        "quantidade": 500
    },
    {
        "_id":5,
        "nome":"Miojo Pompoms",
        "preço": 1.00,
        "lucro": 178.567,
        "categoria":"massas",
        "quantidade": 1.000
    }
]
colecao.delete_many({})
colecao.insert_many(produtos)
print("""
░█████╗░░█████╗░██████╗░██████╗░███████╗███████╗░█████╗░██╗░░░██╗██████╗░
██╔══██╗██╔══██╗██╔══██╗██╔══██╗██╔════╝██╔════╝██╔══██╗██║░░░██║██╔══██╗
██║░░╚═╝███████║██████╔╝██████╔╝█████╗░░█████╗░░██║░░██║██║░░░██║██████╔╝
██║░░██╗██╔══██║██╔══██╗██╔══██╗██╔══╝░░██╔══╝░░██║░░██║██║░░░██║██╔══██╗
╚█████╔╝██║░░██║██║░░██║██║░░██║███████╗██║░░░░░╚█████╔╝╚██████╔╝██║░░██║
░╚════╝░╚═╝░░╚═╝╚═╝░░╚═╝╚═╝░░╚═╝╚══════╝╚═╝░░░░░░╚════╝░░╚═════╝░╚═╝░░╚═╝""")

print("\n")
print("1 - Adicionar Produto")
print("2 - Aumentar Lucro dos Produtos")
print("3 - Apagar Produto")
print("4 - Sair")
print("\n")

while True:
    while True:
        opcao = int(input("Bem-Vindo ao Carrefour: "))
        if opcao<1 or opcao>4:
            print("Não Existe Essa Opção...")
        else:
            break
    match opcao:
        case 1:
            nome = input("Nome do novo produto?: ")
            preco = float(input("E seu preço: "))
            lucro = float(input("E quando que vale nesse produto: "))
            categoria = input("E sua categoria: ")
            quantidade = int(input("E o tanto que tem: "))
            novo_id = colecao.find_one(sort=[("_id",DESCENDING)])
            id = novo_id["_id"]+1
            produtos = {
                "_id":id,
                "nome":nome,
                "preço":preco,
                "lucro":lucro,
                "categoria":categoria,
                "quantidade":quantidade
            }
            if colecao.insert_one(produtos):
                print("Produto Adicionado com Sucesso!")
            else:
                print("Erro Substitua Algumas opções....")
        case 2:
            produtos = colecao.find()
            for p in produtos:
                print(p)
            id = int(input("Qual Produto você deseja aumentar o Lucro: "))
            print(f"Então você escolheu esse OK: ")
            print(colecao.find_one({"lucro":id}))
            novo_lucro = float(input("Então qual seu novo lucro: "))
            if colecao.update_one({"_id":id},{"$set":{"lucro":novo_lucro}}):
               print("Novo Lucro Mudado!")
        case 3:
            produtos = colecao.find()
            for p in produtos:
                print(p)
            id = int(input("Diga o id do produto que você quer deletar: "))
            if colecao.delete_one({"_id":id}):
                print("Pronto esse produto já se foi: ") 
        case 4:
            print("Obrigado volte sempre!")
            break           

            


