# Criando a Classe (O Molde)
class Carro:
    # O método __init__ é o CONSTRUTOR. Ele roda sempre que criamos um carro novo.
    def __init__(self, marca, modelo, cor):
        self.marca = marca      # Atributo (variável do objeto)
        self.modelo = modelo    # Atributo (variável do objeto)
        self.cor = cor          # Atributo (variável do objeto)
        self.velocidade = 0     # Todo carro começa parado

    # Criando um Método (Função do objeto)
    def acelerar(self, quantidade):
        self.velocidade += quantidade
        print(f"O {self.modelo} acelerou para {self.velocidade} km/h!")

    def exibir_info(self):
        print(f"Carro: {self.marca} {self.modelo} | Cor: {self.cor}")


# --- USANDO O CÓDIGO (Criando os Objetos) ---

# Aqui nascem dois objetos diferentes usando o mesmo molde
meu_carro = Carro("Ford", "Mustang", "Vermelho")
carro_do_cliente = Carro("Toyota", "Corolla", "Prata")

# Usando as funções de cada objeto
meu_carro.exibir_info()
meu_carro.acelerar(40)

print("-" * 30)

carro_do_cliente.exibir_info()
carro_do_cliente.acelerar(20)



