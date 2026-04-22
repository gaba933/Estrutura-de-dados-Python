# Define a classe Node que representa um nó em uma árvore binária.
class Node:
  def __init__(self,data):
    self.data = data
    self.right = None
    self.left = None

# Define a classe TreePath que representa uma árvore binária
class TreePath:
  def __init__(self):
    self.root = None
  
  def insert(self,data,node=None):
    # Insere um novo nó na árvore com o valor do elemento desejado.
    # Se a raiz não existe, cria um novo nó como raiz.
    # Caso contrário, percorre a árvore para encontrar a posição correta para inserir o elemento desejado.
    if self.root is None:
      self.root = Node(data)
    else:
      if node is None:
        node = self.root
      if data < node.data:
        if node.left is None:
          node.left = Node(data)
        else:
          self.insert(data,node.left)
      else:
        if node.right is None:
          node.right = Node(data)
        else:
          self.insert(data,node.right)

  def strInorder(self,node=-1,info=''):
    # Retorna uma representação em ordem dos elementos da árvore.
    # Se a raiz não existe, retorna uma string vazia.
    # Caso contrário, percorre a árvore em ordem recursivamente.
    if self.root is None:
      return ''
    else:
      if node == -1:
        node = self.root
      if node.data is not None:
        if node.left is not None:
          info += self.strInorder(node.left)
        info += '' + str(node.data)
        if node.right is not None:
          info += self.strInorder(node.right)
        return info
      else:
        return info
      
  def strPreorder(self,node=-1,info=''):
    # Retorna uma representação em pré-ordem dos elementos da árvore.
    # Se a raiz não existe, retorna uma string vazia.
    # Caso contrário, perecorre a árvore em pré-ordem recursivamente. 
    if self.root is None:
      return ''
    else:
      if node == -1:
        node = self.root
      if node.data is not None:
        info += '' + str(node.data)
        if node.left is not None:
          info += self.strPreorder(node.left)
        if node.right is not None:
          info += self.strPreorder(node.right)
        return info
      else:
        return info

  def strPostorder(self,node=-1,info=''):
    # Retorna uma representação em pós-ordem dos elementos da árvore.
    # Se a raiz não existe, retorna uma string vazia.
    # Caso contrário, perecorre a árvore em pós-ordem recursivamente. 
    if self.root is None:
      return ''
    else:
      if node == -1:
        node = self.root
      if node.data is not None:
        if node.left is not None:
          info += self.strPostorder(node.left)
        if node.right is not None:
          info += self.strPostorder(node.right)
        info +='' + str(node.data)
        return info
      else:
        return info
  
  def search(self,valor,anode=-1):
    # Realiza uma busca pelo elemento desejado da árvore.
    # Se o nó especificado por nulo (-1), inicia a busca pela raiz da árvore.
    if anode == -1:
      anode = self.root
    # Se o nó atual for nulo (None), retorna falso, indicando que o elemento não foi encontrado.
    if anode is None:
      return False
    # Se o nó atual for igual ao elemento desejado, retorna verdadeiro, indicando que o elemento foi encontrado.
    elif valor == anode.data:
      return True
    # Se o elemento desejado for menor que o nó atual, faz uma busca recursiva na subárvore esquerda.
    elif valor < anode.data:
      return self.search(valor,anode.left)
    # Caso contrário, faz uma busca recursiva na subárvore direita.
    else:
      return self.search(valor,anode.right)

  def path(self,node=None,sum=0,path_list=None):
    # Retorna uma lsita contendo as somas de todos os caminhos da raiz até as folhas das árvores
    # Se o nó especificado por nulo (None), inicia o caminho pela raiz da árvore.
    if node is None:
      node = self.root
    # Se a lsita de caminhos não for especificada, cria uma nova lista vazia.
    if path_list is None:
      path_list = []
    # Se o nó atual não for nulo (None), incrementa a soma com o valor do nó atual.
    if node is not None:
      sum += node.data
      # Se o nó atual for uma folha, adiciona a soma à lista de caminhos
      if node.left is None and node.right is None:
        path_list.append(sum)
      # Faz chamadas recursivas para os nós filhos, se existirem.
      if node.left:
        self.path(node.left,sum,path_list)
      if node.right:
        self.path(node.right,sum,path_list)
    # Retorna a lista de caminhos atualizada.
    return path_list

# Cria uma nova instância da classe TreePath.
tree = TreePath()

# Insere os valores na árvore.
tree.insert(61)
tree.insert(34)
tree.insert(67)
tree.insert(19)
tree.insert(50)
tree.insert(66)
tree.insert(94)
tree.insert(20)
tree.insert(55)
tree.insert(64)
tree.insert(70)
tree.insert(95)

# Calcula a lista de caminhos na árvore e armazena em path_list.
path_list = tree.path()

print(path_list) # [134, 200, 258, 292, 317]