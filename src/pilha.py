
# Versão sem menu de seleção.

# Criação das classes
class Cliente:
  def __init__(self,nome,saldo,conta):
    self.nome = nome
    self.saldo = saldo
    self.conta = conta

class Conta:
  def __init__(self,tipo,valor):
    self.tipo = tipo
    self.valor = valor

class Pilha:
  def __init__(self):
    # Inicializa a pilha com uma lista vazia:
    self.items= []

  def empty(self):
    # Identifica se a pilha estiver vazia:
    return len(self.items) == 0
  
  def stack(self,item):
    # Acrescenta um elemento no topo da pilha:
    self.items.append(item)

  def unstack(self):
    # Remove um elemento no topo da pilha:
    if self.empty():
      return None
    return self.items.pop()

  def size(self):
    # Retorna o número de elementos na pilha:
    return len(self.items)

# Implementação da pilha:
pilha = Pilha()
clientes_processados = 0

print("|---| Simulação de Caixa de Banco |---|")

lista_clientes = [
  # Exemplo de lista de clientes:
  Cliente("Scott Richards",100.0,Conta("depósito",500.0)),
  Cliente("Riley Gordon",5000.0,Conta("retirada", 1000.0)),
  Cliente("Ryan Leach",200.0,Conta("retirada", 50.0)),
  Cliente("Amari Nicholson",3000.0,Conta("depósito", 2000.0)),
  Cliente("Marcel Odom",1500.0,Conta("retirada",300.0)),
  Cliente("Isabella Bailey",400.0,Conta("depósito",100.0)),
  Cliente("Nicole Fox",1000.0,Conta("retirada",2000.0)),
  Cliente("Raylee Green",2500.0,Conta("depósito",1500.0)),
  Cliente("Chris Powell",800.0,Conta("retirada",100.0)),
  Cliente("Brett Ellison",500.0,Conta("depósito",300.0))
]
    
print("\nExecutando lista de clientes...")

# Imprime os dados dos clientes:
for i, cliente in enumerate(lista_clientes, start=1):
  pilha.stack(cliente)
  clientes_processados += 1

  if clientes_processados % 5 == 0:
    print("\nTamanho da pilha: ", pilha.size())
    if not pilha.empty():
      proximo_cliente = pilha.unstack()
      print("Próximo cliente a ser atendido: ", proximo_cliente.nome)
      pilha.stack(proximo_cliente)
      # Mantém o contador para o próximo ciclo:
      clientes_processados -= 1



