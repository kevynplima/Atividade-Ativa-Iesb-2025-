import time
import os

class Produto:
    def __init__(self, id, nome, preco, ingredientes):
        self.id = id 
        self.nome = nome
        self.preco = float(preco)
        self.ingredientes = ingredientes

        def __str__(self):
            """Produto exibido no cardapio."""
            return f"ID: {self.id} | {self.nome:<20} | R$ {self.preco:.2f} | Ingredientes: {self.ingredientes}"
        
class Cliente:
    def __init__(self, id, nome, telefone):
        self.id = id
        self.nome = nome
        self.telefone = telefone

        def __str__(self):
            """Exibir dados do cliente."""
            return f"ID: {self.id} | Nome: {self.nome:<20} | Telefone: {self.telefone}"
        
class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self.itens = []
        self.total = 0.0

    def adicionar_item(self, produto):
        """Adicionar produto ao pedido"""
        self.itens.append(produto)
        self.total += produto.preco 
        print(f"\n Item '{produto.nome}' adicionado ao pedido.")

    def exibir_resumo(self):
        """Resumo do pedido"""
        print("\n"+ "="*50)
        print("  RESUMO DO PEDIDO")
        print("="*50)
        print(f"Cliente: {self.cliente.nome}")
        print("-" * 50)
        if not self.itens:
            print("Nenhum item no pedido")
        else: 
            for item in self.itens:
                print(f"- {item.nome:<25} R${item.preco:2f}")
        print("-" * 50)
        print(f"TOTAL DO PEDIDO: R$ {self.total:.2f}")
        print("="*50 + "\n")

class Cafeteria:
    def __init__(self):
        self.produtos = []
        self.clientes = []
        self.pedidos = []
        self._proximo_id_produto = 1
        self._proximo_id_cliente = 1
        self._carregar_dados_iniciais()

    def _carregar_dados_iniciais(self):
        """Carrega produtos e clientes de exemplo para iniciar o sistema."""
        # Produtos
        self.cadastrar_produto("Café Espresso", 5.00, "Grãos de café moídos")
        self.cadastrar_produto("Cappuccino", 8.50, "Café, leite vaporizado, chocolate em pó")
        self.cadastrar_produto("Pão de Queijo", 4.00, "Massa de polvilho com queijo")
        self.cadastrar_produto("Bolo de Fubá", 7.00, "Fubá, ovos, leite, açúcar")
        # Clientes
        self.cadastrar_cliente("Ana Silva", "11987654321")
        self.cadastrar_cliente("Carlos Souza", "21912345678")

    # --- Funções Utilitárias ---
    def _limpar_tela(self):
        """Limpa o console para uma melhor visualização."""
        os.system('cls' if os.name == 'nt' else 'clear')

    def _pressionar_enter_para_continuar(self):
        """Pausa a execução até o usuário pressionar Enter."""
        input("\nPressione Enter para continuar...")

    # --- Funções de Gerenciamento de Produtos ---
    def cadastrar_produto(self, nome, preco, ingredientes):
        """Cria e armazena um novo produto."""
        novo_produto = Produto(self._proximo_id_produto, nome, preco, ingredientes)
        self.produtos.append(novo_produto)
        self._proximo_id_produto += 1
        return novo_produto
    
    def listar_produtos(self):
        """Exibe todos os produtos cadastrados de forma organizada."""
        print("\n--- Cardápio e Produtos ---")
        if not self.produtos:
            print("Nenhum produto cadastrado.")
        else:
            for produto in self.produtos:
                print(produto)
        print("-" * 27)

    def buscar_produto_por_id(self, id_produto):
        """Retorna um objeto Produto com base no seu ID."""
        for produto in self.produtos:
            if produto.id == id_produto:
                return produto
        return None

    # --- Funções de Gerenciamento de Clientes ---
    def cadastrar_cliente(self, nome, telefone):
        """Cria e armazena um novo cliente."""
        novo_cliente = Cliente(self._proximo_id_cliente, nome, telefone)
        self.clientes.append(novo_cliente)
        self._proximo_id_cliente += 1
        return novo_cliente
        
    def listar_clientes(self):
        """Exibe todos os clientes cadastrados."""
        print("\n--- Lista de Clientes ---")
        if not self.clientes:
            print("Nenhum cliente cadastrado.")
        else:
            for cliente in self.clientes:
                print(cliente)
        print("-" * 24)

    def buscar_cliente_por_id(self, id_cliente):
        """Retorna um objeto Cliente com base no seu ID."""
        for cliente in self.clientes:
            if cliente.id == id_cliente:
                return cliente
        return None

    # --- Função Principal de Pedidos ---
    def registrar_pedido(self):
        """Criação de um novo pedido."""
        self._limpar_tela()
        print(">>> REGISTRO DE NOVO PEDIDO <<<")
        
        if not self.clientes:
            print("\n❗️ É necessário cadastrar um cliente antes de fazer um pedido.")
            self._pressionar_enter_para_continuar()
            return
            
        self.listar_clientes()
        try:
            id_cliente = int(input("\nDigite o ID do cliente para o pedido: "))
            cliente_selecionado = self.buscar_cliente_por_id(id_cliente)
            
            if not cliente_selecionado:
                print("\n❌ ID de cliente inválido!")
                self._pressionar_enter_para_continuar()
                return

            novo_pedido = Pedido(cliente_selecionado)
            
            # Loop para adicionar itens
            while True:
                self._limpar_tela()
                print(f"Pedido para o cliente: {cliente_selecionado.nome}")
                novo_pedido.exibir_resumo()
                self.listar_produtos()
                print("\nDigite o ID do produto para adicionar ou '0' para finalizar o pedido.")
                
                escolha = input("Sua escolha: ")
                if escolha == '0':
                    break
                
                try:
                    id_produto = int(escolha)
                    produto_escolhido = self.buscar_produto_por_id(id_produto)
                    if produto_escolhido:
                        novo_pedido.adicionar_item(produto_escolhido)
                    else:
                        print("\n❌ ID de produto inválido!")
                    time.sleep(1) # Pausa para o usuário ver a confirmação
                except ValueError:
                    print("\n❌ Entrada inválida. Por favor, digite um número.")
                    time.sleep(1)

            self.pedidos.append(novo_pedido)
            self._limpar_tela()
            print("🎉 Pedido finalizado com sucesso! 🎉")
            novo_pedido.exibir_resumo()
            self._pressionar_enter_para_continuar()

        except ValueError:
            print("\n❌ Entrada inválida. Por favor, digite o número do ID.")
            self._pressionar_enter_para_continuar()
    
    # --- Função de Relatório ---
    def gerar_relatorio_vendas(self):
        """Exibe um relatório com todos os pedidos realizados e o total geral."""
        self._limpar_tela()
        print("="*50)
        print("          RELATÓRIO DE VENDAS DIÁRIAS")
        print("="*50)

        if not self.pedidos:
            print("\nNenhum pedido foi registrado hoje.")
        else:
            total_geral = 0.0
            for i, pedido in enumerate(self.pedidos, 1):
                print(f"\n--- Pedido #{i} ---")
                print(f"Cliente: {pedido.cliente.nome}")
                print(f"Total do Pedido: R$ {pedido.total:.2f}")
                total_geral += pedido.total
            
            print("\n" + "="*50)
            print(f"TOTAL GERAL DE VENDAS: R$ {total_geral:.2f}")
            print("="*50)
        
        self._pressionar_enter_para_continuar()

    # --- Menus de Interação com o Usuário ---
    def menu_principal(self):
        """Exibe o menu principal e gerencia a navegação."""
        while True:
            self._limpar_tela()
            print("☕ BEM-VINDO AO SISTEMA COFFEE SHOPS TIA ROSA ☕")
            print("\nEscolha uma opção:")
            print("1. Registrar Novo Pedido")
            print("2. Gerenciar Clientes")
            print("3. Gerenciar Produtos (Cardápio)")
            print("4. Ver Relatório de Vendas")
            print("5. Sair do Sistema")
            
            escolha = input("\nDigite sua opção: ")
            
            if escolha == '1':
                self.registrar_pedido()
            elif escolha == '2':
                self.menu_clientes()
            elif escolha == '3':
                self.menu_produtos()
            elif escolha == '4':
                self.gerar_relatorio_vendas()
            elif escolha == '5':
                print("\nSaindo do sistema... Até logo!")
                break
            else:
                print("\n❌ Opção inválida! Tente novamente.")
                time.sleep(1)
    
    def menu_clientes(self):
        """Menu para gerenciamento de clientes."""
        while True:
            self._limpar_tela()
            print("--- GESTÃO DE CLIENTES ---")
            self.listar_clientes()
            print("\n1. Cadastrar Novo Cliente")
            print("2. Voltar ao Menu Principal")
            
            escolha = input("\nDigite sua opção: ")
            if escolha == '1':
                try:
                    nome = input("Digite o nome do cliente: ")
                    telefone = input("Digite o telefone do cliente: ")
                    if nome and telefone:
                        self.cadastrar_cliente(nome, telefone)
                        print("\n✅ Cliente cadastrado com sucesso!")
                    else:
                        print("\n❌ Nome e telefone não podem ser vazios.")
                    time.sleep(1.5)
                except Exception as e:
                    print(f"\n❌ Ocorreu um erro: {e}")
                    time.sleep(1.5)
            elif escolha == '2':
                break
            else:
                print("\n❌ Opção inválida!")
                time.sleep(1)

    def menu_produtos(self):
        """Exibe o submenu para gerenciamento de produtos."""
        while True:
            self._limpar_tela()
            print("--- GESTÃO DE PRODUTOS (CARDÁPIO) ---")
            self.listar_produtos()
            print("\n1. Cadastrar Novo Produto")
            print("2. Voltar ao Menu Principal")

            escolha = input("\nDigite sua opção: ")
            if escolha == '1':
                try:
                    nome = input("Digite o nome do produto: ")
                    preco = float(input("Digite o preço (ex: 8.50): "))
                    ingredientes = input("Digite os ingredientes: ")
                    if nome and preco > 0 and ingredientes:
                        self.cadastrar_produto(nome, preco, ingredientes)
                        print("\n✅ Produto cadastrado com sucesso!")
                    else:
                        print("\n❌ Dados do produto inválidos.")
                    time.sleep(1.5)
                except ValueError:
                    print("\n❌ Preço inválido. Use ponto para decimais (ex: 5.00).")
                    time.sleep(1.5)
                except Exception as e:
                    print(f"\n❌ Ocorreu um erro: {e}")
                    time.sleep(1.5)
            elif escolha == '2':
                break
            else:
                print("\n❌ Opção inválida!")
                time.sleep(1)


# --- PONTO DE ENTRADA DO PROGRAMA ---
if __name__ == "__main__":
    sistema = Cafeteria()
    sistema.menu_principal()       



        

                
