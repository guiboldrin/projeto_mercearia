from datetime import datetime
from Models import *
from DAO import *

class ControllerCategoria:
    def cadastraCategoria(self, novaCategoria):
        existe = False
        x = DaoCategoria.ler()
        for i in x:
            if i.categoria == novaCategoria:
                existe = True

        if not existe:
            DaoCategoria.salvar(novaCategoria)
            print('Categoria cadastrada com sucesso')
        else:
            print('A categoria que deseja cadastrar já existe')

    def removerCategoria(self, categoriaRemover):
        x = DaoCategoria.ler()
        cat = list(filter(lambda x: x.categoria == categoriaRemover, x))
        if len(cat) <=0:
            print('A categoria que deseja remover não existe')
        else:
            for i in range(len(x)):
                if x[i].categoria == categoriaRemover:
                    del x[i]
                    break
            print('Categoria removida com sucesso')

            with open('categoria.txt', 'w') as arq:
                for i in x:
                    arq.writelines(i.categoria)
                    arq.writelines('\n')

        estoque = DaoEstoque.ler()
        estoque = list(map(lambda x: Estoque(Produtos(x.produto.nome, x.produto.preco, 'Sem categoria'), x.quantidade) 
                                             if(x.produto.categoria == categoriaRemover)else (x), estoque))

        with open('estoque.txt', 'w') as arq:
            for i in estoque:
                arq.writelines(i.produto.nome + '|' + i.produto.preco + '|' + i.produto.categoria + '|' + str(i.quantidade))
                arq.writelines('\n')

    def alterarCategoria(self, categoriaAlterar, categoriaAlterada):
        x = DaoCategoria.ler()
        cat = list(filter(lambda x: x.categoria == categoriaAlterar, x))

        if len(cat) > 0:
            cat1 = list(filter(lambda x: x.categoria == categoriaAlterada, x))
            if len(cat1) == 0:
                x = list(map(lambda x: Categoria(categoriaAlterada) if(x.categoria == categoriaAlterar) else(x), x))
                print('Categoria alterada com sucesso')

                estoque = DaoEstoque.ler()
                estoque = list(map(lambda x: Estoque(Produtos(x.produto.nome, x.produto.preco, categoriaAlterada), x.quantidade) 
                                             if(x.produto.categoria == categoriaAlterar)else (x), estoque))

                with open('estoque.txt', 'w') as arq:
                    for i in estoque:
                        arq.writelines(i.produto.nome + '|' + i.produto.preco + '|' + i.produto.categoria + '|' + str(i.quantidade))
                        arq.writelines('\n')
        

            else:
                print('A categoria para qual deseja alterar já existe')     

        else:
            print('A categoria que deseja alterar não existe')        

        with open('categoria.txt', 'w') as arq:
            for i in x:
                arq.writelines(i.categoria)
                arq.writelines('\n')

    def mostrarCategoria(self):
        categorias = DaoCategoria.ler()
        if len(categorias) == 0:
            print('Categoria vazia')
        else:
            print('==========Categorias==========')
            for i in categorias:
                print(f'Categoria: {i.categoria}')
                print('-------------------------')


class ControllerEstoque:
    def cadastraProduto(self, nome, preco, categoria, quantidade):
        x = DaoEstoque.ler()
        y = DaoCategoria.ler()
        h = list(filter(lambda x: x.categoria == categoria, y))
        est = list(filter(lambda x: x.produto.nome == nome, x))
        if len(h)>0:
            if len(est) == 0:
                produto = Produtos(nome, preco, categoria)
                DaoEstoque.salvar(produto, quantidade)
                print('Produto cadastrado com sucesso')
            else:
                print('Produto já existe em estoque')
        else:
            print('Categoria inexistente')

    def removerProduto(self, nome):
        x = DaoEstoque.ler()
        est = list(filter(lambda x: x.produto.nome == nome, x))
        if len(est) > 0:
            for i in range(len(x)):
                if x[i].produto.nome == nome:
                    del x[i]
                    break
            print('Produto removido com sucesso')
        else:
            print('O produto que deseja remover não existe')

        with open('estoque.txt', 'w') as arq:
            for i in x:
                arq.writelines(i.produto.nome + '|' + str(i.produto.preco) + '|' + i.produto.categoria + '|' + str(i.quantidade))
                arq.writelines('\n')

    def alterarProduto(self, nomeAlterar, novoNome, novoPreco, novaCategoria, novaQuantidade):
        x = DaoEstoque.ler()
        y = DaoCategoria.ler()
        h = list(filter(lambda x: x.categoria == novaCategoria, y))
        if len(h) > 0:
            est = list(filter(lambda x: x.produto.nome == nomeAlterar, x))
            if len(est) > 0:
                est = list(filter(lambda x: x.produto.nome == novoNome, x))
                if len(est) == 0:
                    x = list(map(lambda x: Estoque(Produtos(novoNome, novoPreco, novaCategoria), novaQuantidade)if(x.produto.nome == nomeAlterar) else (x), x))
                    print('Produto alterado com sucesso')
                else:
                    print('O produto que deseja alterar já existe')
            else:
                print('O produto que deseja alterar não existe')
        
            with open('estoque.txt', 'w') as arq:
                for i in x:
                    arq.writelines(i.produto.nome + '|' + str(i.produto.preco) + '|' + i.produto.categoria + '|' + str(i.quantidade))
                    arq.writelines('\n')
        else:
            print('A categoria informada não existe')

    def mostrarEstoque(self):
        estoque = DaoEstoque.ler()
        if len(estoque) == 0:
            print('Estoque vazio')
        else:
            print('==========Produtos==========')
            for i in estoque:
                print(f'Nome: {i.produto.nome}\n'
                      f'Preço: {i.produto.preco}\n'
                      f'Categoria: {i.produto.categoria}\n'
                      f'Quantidade: {i.quantidade}')
                print('--------------------')


class ControllerVenda:
    def cadastraVenda(self, nomeProduto, vendedor, comprador, quantidadeVendida):
        x = DaoEstoque.ler()
        temp_estoque = []
        existe = False
        quantidade = False
        
        for i in x:
            if existe == False:
                if i.produto.nome == nomeProduto:
                    existe = True
                    if int(i.quantidade) >= int(quantidadeVendida):
                        quantidade = True
                        i.quantidade = int(i.quantidade) - int(quantidadeVendida)

                        vendido = Venda(Produtos(i.produto.nome, i.produto.preco, i.produto.categoria), vendedor, comprador, quantidadeVendida)
                        valorCompra = int(quantidadeVendida) * float(i.produto.preco)

                        DaoVenda.salvar(vendido)
            temp_estoque.append(Estoque(Produtos(i.produto.nome, i.produto.preco, i.produto.categoria), i.quantidade))          

        arq = open('estoque.txt', 'w')
        arq.write('')

        for i in temp_estoque:
            with open('estoque.txt', 'a') as arq:
                arq.writelines(i.produto.nome + '|' + str(i.produto.preco) + '|' + i.produto.categoria + '|' + str(i.quantidade))
                arq.writelines('\n')
            
        if existe == False:
            print('O produto não existe')
            return None
        elif not quantidade:
            print('A quantidade vendida não contem em estoque')
            return None
        else:
            print('Venda realizada com sucesso')
            return valorCompra

    def relatorioVendas(self):
        vendas = DaoVenda.ler()
        produtos = []
        for i in vendas:
            nome = i.itensVendidos.nome
            quantidade = i.quantidadeVendida
            tamanho = list(filter(lambda x: x['produto'] == nome, produtos))
            if len(tamanho)>0:
                produtos = list(map(lambda x: {'produto': nome, 'quantidade': int(x['quantidade'])+int(quantidade)} if(x['produto'] == nome) else(x), produtos))
            else:
                produtos.append({'produto': nome, 'quantidade': int(quantidade)})

        ordenado = sorted(produtos, key=lambda k: k['quantidade'], reverse=True)

        print('Esses são os produtos mais vendidos')
        a = 1
        for i in ordenado:
            print(f'==========Produto [{a}]==========')
            print(f"Produto:  {i['produto']}\nQuantidade: {i['quantidade']}")
            print('------------------------------')
            a += 1

    def mostrarVendas(self, dataInicio, dataTermino):
        vendas = DaoVenda.ler()
        dataInicio1 = datetime.strptime(dataInicio, '%d/%m/%Y') 
        dataTermino1 = datetime.strptime(dataTermino, '%d/%m/%Y') 
        
        vendasSelecionadas = list(filter(lambda x: datetime.strptime(x.data, '%d/%m/%Y') >= dataInicio1
                                        and datetime.strptime(x.data, '%d/%m/%Y') <= dataTermino1, vendas))

        cont = 1
        total = 0
        for i in vendasSelecionadas:
            print(f'==========Venda [{cont}]==========')
            print(f'Nome: {i.itensVendidos.nome}\n'
                  f'Preço: {i.itensVendidos.preco}\n'
                  f'Categoria: {i.itensVendidos.categoria}\n'
                  f'Vendedor: {i.vendedor}\n'
                  f'Cliente: {i.comprador}\n'
                  f'Quantidade: {i.quantidadeVendida}\n'
                  f'Data: {i.data}\n')
            total += float(i.itensVendidos.preco) * int(i.quantidadeVendida)
            cont +=1

        print(f'Total vendido: R${total}')


class ControllerFornecedor:
    def cadastraFornecedor(self, nome, categoria, telefone, cnpj):
        x = DaoFornecedor.ler()
        listaCnpj = list(filter(lambda x: x.cnpj == cnpj, x))
        listaTelefone = list(filter(lambda x: x.telefone == telefone, x))
        if len(listaCnpj) > 0:
            print('O cnpj já existe')
        elif len(listaTelefone) > 0:
            print('O telefone já existe')
        else:
            if len(cnpj) == 14 and len(telefone) == 11:
                DaoFornecedor.salvar(Fornecedor(nome, cnpj, telefone, categoria))
                print('Fornecedor cadastrado com sucesso')
            else:
                print('Digite um telefone ou CNPJ válido')

    def alterarFornecedor(self, nomeAlterar, novoNome, novaCategoria, novoTelefone, novoCnpj):
        x = DaoFornecedor.ler()
        est = list(filter(lambda x: x.nome == nomeAlterar, x))
        if len(est) > 0:
            est = list(filter(lambda x: x.cnpj == novoCnpj, x))
            if len(est) == 0:
                x = list(map(lambda x: Fornecedor(novoNome, novoCnpj, novoTelefone, novaCategoria) if(x.nome == nomeAlterar) else (x), x))
                print('Fornecedor alterado com sucesso')
            else:
                print('CNPJ já existe')
        else:
            print('O Fornecedor que deseja alterar não existe')

        with open('fornecedor.txt', 'w') as arq:
            for i in x:
                arq.writelines(i.nome + '|' + i.cnpj + '|' + i.telefone + '|' + str(i.categoria))
                arq.writelines('\n')
            
    def removeFornecedor(self, nome):
        x = DaoFornecedor.ler()
        forn = list(filter(lambda x: x.nome == nome, x))
        if len(forn) > 0:
            for i in range(len(x)):
                if x[i].nome == nome:
                    del(x[i])
                    break
            print('Fornecedor removido com sucesso')
        else:
            print('O fornecedor que deseja remover não existe')

        with open('fornecedor.txt', 'w') as arq:
            for i in x:
                arq.writelines(i.nome + '|' + i.cnpj + '|' + i.telefone + '|' + str(i.categoria))
                arq.writelines('\n')

    def mostrarFornecedores(self):
        x = 1
        fornecedores = DaoFornecedor.ler()

        if len(fornecedores) <= 0:
            print('Lista de fornecedores vazia')

        print('==========Fornecedores==========')
        for i in fornecedores:
            print(f'Fornecedor: {x}\n'
                  f'Categoria: {i.categoria}\n'
                  f'Nome: {i.nome}\n'
                  f'CNPJ: {i.cnpj}\n'
                  f'Telefone: {i.telefone}')
            print('-------------------------')
            x += 1


class ControllerClientes:
    def cadastraClientes(self, nome, telefone, cpf, email, endereco):
        x = DaoPessoa.ler()
        listaCpf = list(filter(lambda x: x.cpf == cpf, x))
        if len(listaCpf) > 0:
            print('CPF já existe')
        else:
            if len(cpf) == 11 and len(telefone) == 11:
                DaoPessoa.salvar(Pessoa(nome, telefone, cpf, email, endereco))
                print('Cliente cadastrado com sucesso')
            else:
                print('Digite um CPF ou telefone válido')

    def alterarClientes(self, nomeAlterar, novoNome, novoTelefone, novoCpf, novoEmail, novoEndereco):
        x = DaoPessoa.ler()
        cli = list(filter(lambda x: x.nome == nomeAlterar, x))
        if len(cli) > 0:
            x = list(map(lambda x: Pessoa(novoNome, novoTelefone, novoCpf, novoEmail, novoEndereco) if(x.nome == nomeAlterar) else(x), x))
            print('Cliente alterado com sucesso')
        else:
            print('O cliente que deseja alterar não existe')

        with open('clientes.txt', 'w') as arq:
            for i in x:
                arq.writelines(i.nome + '|' + i.telefone + '|' + i.cpf + '|' + i.email+ '|' + i.endereco)
                arq.writelines('\n')

    def removerClientes(self, nome):
        x = DaoPessoa.ler()
        cli = list(filter(lambda x: x.nome == nome, x))
        if len(cli) > 0:
            for i in range(len(x)):
                if x[i].nome == nome:
                    del(x[i])
                    break
            print('Cliente removido com sucesso')
        else:
            print('O Cliente que deseja remover não existe')

        with open('clientes.txt', 'w') as arq:
            for i in x:
                arq.writelines(i.nome + '|' + i.telefone + '|' + i.cpf + '|' + i.email+ '|' + i.endereco)
                arq.writelines('\n')

    def mostrarClientes(self):
        x = 1
        clientes = DaoPessoa.ler()

        if len(clientes) <= 0:
            print('Lista de clientes vazia')

        print('==========Clientes==========')
        for i in clientes:
            print(f'Cliente: {x}\n'
                  f'Nome: {i.nome}\n'
                  f'Email: {i.email}\n'
                  f'CPF: {i.cpf}\n'
                  f'Endereço: {i.endereco}\n'
                  f'Telefone: {i.telefone}')
            print('---------------------------------------')
            x += 1


class ControllerFuncionario:
    def cadastraFuncionario(self, clt, nome, telefone, cpf, email, endereco):
        x = DaoFuncionario.ler()
        listaCpf = list(filter(lambda x: x.cpf == cpf, x))
        listaClt = list(filter(lambda x: x.clt == clt, x))
        if len(listaCpf) > 0:
            print('CPF já existente')
        elif len(listaClt) > 0:
            print('CLT já existente')
        else: 
            if len(cpf) == 11 and len(telefone) == 11:
                DaoFuncionario.salvar(Funcionario(nome, clt, telefone, cpf, email, endereco))
                print('Funcionario cadastrado com sucesso')
            else:
                print('Digite um CPF ou telefone válidos')

    def alterarFuncionario(self, nomeAlterar, novoClt, novoNome, novoTelefone, novoCpf, novoEmail, novoEndereco):
        x = DaoFuncionario.ler()
        fun = list(filter(lambda x: x.nome == nomeAlterar, x))
        if len(fun) > 0:
            x = list(map(lambda x: Funcionario(novoNome, novoClt, novoTelefone, novoCpf, novoEmail, novoEndereco) if(x.nome == nomeAlterar) else(x), x))
            print('Funcionario alterado com sucesso')
        else:
            print('O Funcionario que deseja alterar não existe')

        with open('funcionarios.txt', 'w') as arq:
            for i in x:
                arq.writelines(i.nome + '|' + i.clt + '|' + i.telefone + '|' + i.cpf + '|' + i.email+ '|' + i.endereco)
                arq.writelines('\n')      
            
    def removerFuncionario(self, nome):
            x = DaoFuncionario.ler()
            fun = list(filter(lambda x: x.nome == nome, x))
            if len(fun) > 0:
                for i in range(len(x)):
                    if x[i].nome == nome:
                        del(x[i])
                        break
                print('Funcionario removido com sucesso')
            else:
                print('O Funcionario que deseja remover não existe')

            with open('funcionarios.txt', 'w') as arq:
                for i in x:
                    arq.writelines(i.clt + '|' + i.nome + '|' + i.telefone + '|' + i.cpf + '|' + i.email + '|' + i.endereco)
                    arq.writelines('\n')

    def mostrarFuncionario(self):
            x = 1
            funcionarios = DaoFuncionario.ler()

            if len(funcionarios) <= 0:
                print('Lista de funcionarios vazia')

            print('==========Funcionarios==========')
            for i in funcionarios:
                print(f'Funcionario: {x}\n'
                    f'Nome: {i.nome}\n'
                    f'CLT: {i.clt}\n'
                    f'Email: {i.email}\n'
                    f'CPF: {i.cpf}\n'
                    f'Endereço: {i.endereco}\n'
                    f'Telefone: {i.telefone}')
                print('---------------------------------------')
                x += 1
