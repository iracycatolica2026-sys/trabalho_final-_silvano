
# ==========================================================
# PROJETO: ACOMPANHAMENTO DE STATUS DE PRODUTOS
# VERSÃO 2: DESIGN PATTERN OBSERVER
# ==========================================================


# ----------------------------------------------------------
# CLASSE OBSERVADORPRODUTO
# Classe-base que define o comportamento esperado
# de todos os observadores.
# ----------------------------------------------------------

class ObservadorProduto:

    def atualizar(self, produto):
        raise NotImplementedError(
            "As subclasses devem implementar o método atualizar()."
        )


# ----------------------------------------------------------
# CLASSE ESTOQUE
# Observador responsável por acompanhar o estoque.
# ----------------------------------------------------------

class Estoque(ObservadorProduto):

    def atualizar(self, produto):

        if produto.status == "Em estoque":
            print(f"[ESTOQUE] {produto.nome} está disponível.")

        elif produto.status == "Reservado":
            print(f"[ESTOQUE] {produto.nome} foi reservado. Atualizando quantidade.")

        elif produto.status == "Vendido":
            print(f"[ESTOQUE] {produto.nome} saiu do estoque.")


# ----------------------------------------------------------
# CLASSE FINANCEIRO
# Observador responsável pelas movimentações financeiras.
# ----------------------------------------------------------

class Financeiro(ObservadorProduto):

    def atualizar(self, produto):

        if produto.status == "Vendido":
            print(f"[FINANCEIRO] Registrar venda do produto {produto.nome}.")

        elif produto.status == "Reservado":
            print(f"[FINANCEIRO] Aguardando confirmação da venda de {produto.nome}.")


# ----------------------------------------------------------
# CLASSE CLIENTE
# Observador responsável por comunicar o cliente.
# ----------------------------------------------------------

class Cliente(ObservadorProduto):

    def atualizar(self, produto):

        if produto.status == "Reservado":
            print(f"[CLIENTE] Seu produto {produto.nome} foi reservado.")

        elif produto.status == "Para entrega":
            print(f"[CLIENTE] Seu produto {produto.nome} está aguardando entrega.")

        elif produto.status == "Despachado":
            print(f"[CLIENTE] Seu produto {produto.nome} foi despachado.")

        elif produto.status == "Recebido":
            print(f"[CLIENTE] Seu produto {produto.nome} foi entregue com sucesso!")

#adicionado para teste
class Seguranca(ObservadorProduto):

    def atualizar(self, produto):

        if produto.status == "Vendido":
            print(
                f"[SEGURANÇA] Venda identificada: "
                f"{produto.nome}"
            )

# ----------------------------------------------------------
# CLASSE LOGISTICA
# Observador responsável pela movimentação e entrega.
# ----------------------------------------------------------

class Logistica(ObservadorProduto):

    def atualizar(self, produto):

        if produto.status == "Para entrega":
            print(f"[LOGISTICA] Preparar {produto.nome} para entrega.")

        elif produto.status == "Em análise":
            print(f"[LOGISTICA] Verificar informações de entrega de {produto.nome}.")

        elif produto.status == "Despachado":
            print(f"[LOGISTICA] {produto.nome} saiu para transporte.")

        elif produto.status == "Recebido":
            print(f"[LOGISTICA] Entrega de {produto.nome} finalizada.")


# ----------------------------------------------------------
# CLASSE PRODUTO
# Responsável por armazenar os dados e controlar o status.
#
# OBSERVAÇÃO:
# Nesta versão, Produto não conhece os setores diretamente.
# Ele trabalha com uma lista de observadores.
# ----------------------------------------------------------

class Produto:

    STATUS_VALIDOS = [
        "Em estoque",
        "Reservado",
        "Vendido",
        "Para entrega",
        "Em análise",
        "Despachado",
        "Recebido"
    ]

    def __init__(self, nome, codigo):

        self.nome = nome
        self.codigo = codigo
        self.status = "Em estoque"

        # Lista que armazena os observadores cadastrados (array)
        self.observadores = []

    # Cadastra um novo observador
    def adicionar_observador(self, observador):

        if not isinstance(observador, ObservadorProduto):
            raise TypeError("O objeto precisa ser um ObservadorProduto.")

        if observador not in self.observadores:
            self.observadores.append(observador)
            print(f"[SISTEMA] Observador {observador.__class__.__name__} cadastrado.")

    # Remove um observador
    def remover_observador(self, observador):

        if observador in self.observadores:
            self.observadores.remove(observador)
            print(f"[SISTEMA] Observador {observador.__class__.__name__} removido.")

    # Notifica todos os observadores cadastrados
    def notificar_observadores(self):

        for observador in self.observadores:
            observador.atualizar(self)

    # Altera o status e dispara as notificações
    def alterar_status(self, novo_status):

        if novo_status not in self.STATUS_VALIDOS:
            print(f"\n[ERRO] Status '{novo_status}' não é válido.")
            return

        if novo_status == self.status:
            print(f"\n[AVISO] O produto já está com o status '{novo_status}'.")
            return

        self.status = novo_status

        print("\n" + "=" * 55)
        print(f"PRODUTO: {self.nome} | CÓDIGO: {self.codigo}")
        print(f"NOVO STATUS: {self.status}")
        print("=" * 55)

        # Avisa todos os observadores cadastrados
        self.notificar_observadores()

        print("=" * 55)


# ----------------------------------------------------------
# PROGRAMA PRINCIPAL
# Criação dos objetos e cadastro dos observadores.
# ----------------------------------------------------------

def main():

    print("\nSISTEMA DE ACOMPANHAMENTO DE PRODUTOS")
    print("VERSÃO 2 - DESIGN PATTERN OBSERVER")

    # Criando o produto
    produto1 = Produto("Notebook", 101)
    produto2 = Produto("TV", 102)

    # Criando os observadores
    estoque = Estoque()
    financeiro = Financeiro()
    cliente = Cliente()
    logistica = Logistica()
    seguranca = Seguranca()

    # Cadastrando os observadores no produto
    produto1.adicionar_observador(estoque)
    produto1.adicionar_observador(financeiro)
    produto1.adicionar_observador(logistica)
    produto1.adicionar_observador(seguranca)

    # Cadastrando os observadores no produto
    produto2.adicionar_observador(estoque)
    produto2.adicionar_observador(financeiro)
    produto2.adicionar_observador(cliente)
    
    
    #produto1
    print("\nProduto cadastrado com sucesso!")
    print(f"Nome: {produto1.nome}")
    print(f"Código: {produto1.codigo}")
    print(f"Status inicial: {produto1.status}")

    #produto2
    print("\nProduto cadastrado com sucesso!")
    print(f"Nome: {produto2.nome}")
    print(f"Código: {produto2.codigo}")
    print(f"Status inicial: {produto2.status}")
    
    # Simulando as mudanças de status produto1
    produto1.alterar_status("Reservado")
    produto1.alterar_status("Vendido")
    produto1.alterar_status("Para entrega")
    produto1.alterar_status("Em análise")
    produto1.alterar_status("Despachado")
    produto1.alterar_status("Recebido")
    
    # Simulando as mudanças de status produto2
    produto2.alterar_status("Reservado")
    produto2.alterar_status("Vendido")
    produto2.alterar_status("Para entrega")
    produto2.alterar_status("Em análise")
    produto2.alterar_status("Despachado")
    produto2.alterar_status("Recebido")

    # Demonstração: removendo um observador
    print("\n\nDEMONSTRAÇÃO: REMOVENDO O OBSERVADOR CLIENTE")

    produto1.remover_observador(cliente)

    # O cliente não receberá mais notificações
    produto1.alterar_status("Reservado")
    


# Executa o programa principal
if __name__ == "__main__":
    main()
