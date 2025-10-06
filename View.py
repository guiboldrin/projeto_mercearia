from Controller import *
import os.path

def criarArquivos(*nome):
    for i in nome:
        if not os.path.exists(i):
            with open(i, 'w') as arq:
                arq.write('')

criarArquivos('categoria.txt', 'clientes.txt', 'estoque.txt', 'fornecedor.txt', 'funcionarios.txt', 'venda.txt')

if __name__ == '__main__':
    while True:
        local = int(input('Digite 1 para acessar [ Categorias ]\n'
                          'Digite 2 para acessar [ Estoque ]\n'
                          'Digite 3 para acessar [ Fornecedor ]\n'
                          'Digite 4 para acessar [ Cliente ]\n'
                          'Digite 5 para acessar [ Funcionario ]\n'
                          'Digite 6 para acessar [ Vendas ]\n'
                          'Digite 7 para ver os produtos mais vendidos\n'
                          'Digite 8 para sair\n'))
        
        if local == 1:
            cat = ControllerCategoria()
            while True:
                decidir = int(input('Digite 1 para cadastrar uma categoria\n'
                          'Digite 2 para remover uma categoria\n'
                          'Digite 3 para alterar uma categoria\n'
                          'Digite 4 para mostrar as caregorias cadastradas\n'
                          'Digite 5 para sair\n'))
                
                if decidir == 1:
                    categoria = input('Digite a categoria que deseja cadastrar\n')
                    cat.cadastraCategoria(categoria)
                elif decidir == 2:
                    categoria = input('Digite a categoria que deseja remover\n')
                    cat.removerCategoria(categoria)
                elif decidir == 3:
                    categoria = input('Digite a categoria que deseja alterar\n')
                    novaCategoria = input('Digite a categoria para qual deseja alterar\n')
                    cat.alterarCategoria(categoria, novaCategoria)
                elif decidir == 4:
                    cat.mostrarCategoria()
                else:
                    break
        
        elif local == 2:
            est = ControllerEstoque()
            while True:
                decidir = int(input('Digite 1 para cadastrar um produto\n'
                          'Digite 2 para remover um produto\n'
                          'Digite 3 para alterar um produto\n'
                          'Digite 4 para ver o estoque\n'
                          'Digite 5 para sair\n'))
            
                if decidir == 1:
                    estoque = input('Digite o nome do produto que deseja cadastrar\n')
                    preco = input('Digite o preço do produto que deseja cadastrar\n')
                    categoria = input('Digite a categoria do produto que deseja cadastrar\n')
                    quantidade = input('Digite a quantidade do produto que deseja cadastrar\n')
                    est.cadastraProduto(estoque, preco, categoria, quantidade)
                elif decidir == 2:
                    estoque = input('Digite o produto que deseja remover\n')
                    est.removerProduto(estoque)
                elif decidir == 3:
                    estoque = input('Digite o nome do produto que deseja alterar\n')
                    novoProduto = input('Digite o nome do produto para qual deseja alterar\n')
                    novoPreco = input('Digite o preço do produto para qual deseja alterar\n')
                    novaCategoria = input('Digite a categoria do produto para qual deseja alterar\n')
                    novaQuantidade = input('Digite a quantidade do produto para qual deseja alterar\n')
                    est.alterarProduto(estoque, novoProduto, novoPreco, novaCategoria, novaQuantidade)
                elif decidir == 4:
                    est.mostrarEstoque()
                else:
                    break
                
        elif local == 3:
            forn = ControllerFornecedor()
            while True:
                decidir = int(input('Digite 1 para cadastrar um fornecedor\n'
                          'Digite 2 para remover um fornecedor\n'
                          'Digite 3 para alterar um fornecedor\n'
                          'Digite 4 para mostrar os fornecedores\n'
                          'Digite 5 para sair\n'))
                  
                if decidir == 1:
                    nome = input('Digite o nome do fornecedor que deseja cadastrar\n')
                    categoria = input('Digite a categoria do fornecedor que deseja cadastrar\n')
                    telefone= input('Digite o telefone do fornecedor que deseja cadastrar\n')
                    cnpj = input('Digite o CNPJ do fornecedor que deseja cadastrar\n')
                    forn.cadastraFornecedor(nome, categoria, telefone, cnpj)
                elif decidir == 2:
                    nome = input('Digite o fornecedor que deseja remover\n')
                    forn.removeFornecedor(nome)
                elif decidir == 3:
                    nome = input('Digite o nome do fornecedor que deseja alterar\n')
                    novoNome = input('Digite o nome do fornecedor para qual deseja alterar\n')
                    novoCategoria = input('Digite a categoria do fornecedor para qual deseja alterar\n')
                    novoTelefone = input('Digite o telefone do fornecedor para qual deseja alterar\n')
                    novoCNPJ = input('Digite o CNPJ do fornecedor para qual deseja alterar\n')
                    forn.alterarFornecedor(nome, novoNome, novoCategoria, novoTelefone, novoCNPJ)
                elif decidir == 4:
                    forn.mostrarFornecedores()
                else:
                    break

        elif local == 4:
            cli = ControllerClientes()
            while True:
                decidir = int(input('Digite 1 para cadastrar um cliente\n'
                          'Digite 2 para remover um cliente\n'
                          'Digite 3 para alterar um cliente\n'
                          'Digite 4 para mostrar os clientes\n'
                          'Digite 5 para sair\n'))

                if decidir == 1:
                    nome = input('Digite o nome do cliente que deseja cadastrar\n')
                    email = input('Digite o email do cliente que deseja cadastrar\n')
                    telefone= input('Digite o telefone do cliente que deseja cadastrar\n')
                    cpf = input('Digite o CPF do cliente que deseja cadastrar\n')
                    endereco = input('Digite o endereço do cliente que deseja cadastrar\n')
                    cli.cadastraClientes(nome, telefone, cpf, email, endereco)
                elif decidir == 2:
                    nome = input('Digite o cliente que deseja remover\n')
                    cli.removerClientes(nome)
                elif decidir == 3:
                    nome = input('Digite o nome do cliente que deseja alterar\n')
                    novoNome = input('Digite o nome do cliente para qual deseja alterar\n')
                    novoEmail = input('Digite o email do cliente para qual deseja alterar\n')
                    novoTelefone= input('Digite o telefone do cliente para qual deseja alterar\n')
                    novoCpf = input('Digite o CPF do cliente para qual deseja alterar\n')
                    novoEndereco = input('Digite o endereço do cliente para qual deseja alterar\n')
                    cli.alterarClientes(nome, novoNome, novoTelefone, novoCpf, novoEmail, novoEndereco)
                elif decidir == 4:
                    cli.mostrarClientes()
                else:
                    break
    
        elif local == 5:
            fun = ControllerFuncionario()
            while True:
                decidir = int(input('Digite 1 para cadastrar um funcionario\n'
                          'Digite 2 para remover um funcionario\n'
                          'Digite 3 para alterar um funcionario\n'
                          'Digite 4 para mostrar os funcionarios\n'
                          'Digite 5 para sair\n'))

                if decidir == 1:
                    nome = input('Digite o nome do funcionario que deseja cadastrar\n')
                    email = input('Digite o email do funcionario que deseja cadastrar\n')
                    telefone= input('Digite o telefone do funcionario que deseja cadastrar\n')
                    cpf = input('Digite o CPF do funcionario que deseja cadastrar\n')
                    endereco = input('Digite o endereço do funcionario que deseja cadastrar\n')
                    clt = input('Digite a CLT do funcionario que deseja cadastrar\n')
                    fun.cadastraFuncionario(clt, nome, telefone, cpf, email, endereco)
                elif decidir == 2:
                    nome = input('Digite o funcionario que deseja remover\n')
                    fun.removerFuncionario(nome)
                elif decidir == 3:
                    nome = input('Digite o nome do funcionario que deseja alterar\n')
                    novoNome = input('Digite o nome do funcionario para qual deseja alterar\n')
                    novoEmail = input('Digite o email do funcionario para qual deseja alterar\n')
                    novoTelefone= input('Digite o telefone do funcionario para qual deseja alterar\n')
                    novoCpf = input('Digite o CPF do funcionario para qual deseja alterar\n')
                    novoEndereco = input('Digite o endereço do funcionario para qual deseja alterar\n')
                    novoClt = input('Digite a CLT do funcionario para qual deseja alterar\n')
                    fun.alterarFuncionario(nome, novoClt, novoNome, novoTelefone, novoCpf, novoEmail, novoEndereco)
                elif decidir == 4:
                    fun.mostrarFuncionario()
                else:
                    break

        elif local == 6:
            ven = ControllerVenda()
            while True:
                decidir = int(input('Digite 1 para realizar uma venda\n'
                          'Digite 2 para ver as vendas\n'
                          'Digite 3 para sair\n'))

                if decidir == 1:
                    produto = input('Digite o nome do produto\n')
                    nomeVendedor = input('Digite o nome do vendedor\n')
                    nomeCliente= input('Digite o nome do cliente\n')
                    qtd = input('Digite a quantidade\n')
                    ven.cadastraVenda(produto, nomeVendedor, nomeCliente, qtd)
                elif decidir == 2:
                    dataInicio = input('Digite a data de inicio\n')
                    dataFinal = input('Digite a data de termino\n')
                    ven.mostrarVendas(dataInicio, dataFinal)
                else:
                    break

        elif local == 7:
            prod = ControllerVenda()
            prod.relatorioVendas()

        elif local == 8:
            break

        else:
            print('Digite uma opção válida!')