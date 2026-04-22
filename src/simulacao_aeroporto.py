class Node:
    
    def __init__(self, data, next=None):
        
        self.data = data
        self.next = next
        

class Pouso:
    """
    Fila dinamica
    """

    def __init__(self, data  = None):
        self.front = None
        self.rear = None
        self.size = 0
        
        # se na criacao da fila, um dado ja for passado
        # usa a funcao enqueue para adicionar esse dado
        if data is not None:
            self.enqueue(data)

    def enqueue(self, data):
        """
        Adiciona um elemento no final da fila
        """

        # cria um novo noh com o dado informado, mas que 
        # nao aponta para nenhum outro, ja que sera o ultimo da fila
        tempNode = Node(data)
            
        # se a fila esta vazia, o element rear
        # ira receber o novo noh.
        # Nesse caso,o elemento front devera apontar para 
        # o mesmo noh do elemento rear
        if self.rear is None:
            self.rear = tempNode
            self.front = self.rear
            
        else:
            
            # o noh rear sera substituido pelo novo noh e, por isso,
            # deve apontar para o novo noh
            self.rear.next = tempNode
            
            # o noh rear aponta para o novo noh
            self.rear = tempNode
        
        self.size += 1

    def dequeue(self):
        """
        Retorna e remove o elemento no inicio da fila
        """
        
        if self.size == 0:
            print("Fila vazia")
            return None
        
        # pega o dado do elemento front atual
        data = self.front.data
        
        # o novo elemento front sera o noh que o 
        # elemento front que esta sendo removido estava apontando antes
        self.front = self.front.next
        
        # caso o novo elemento front seja None (ou seja, a fila ficou vazia) 
        # o elemento rear tambem deve ser setado como none
        if self.front is None:
            self.rear = None
        
        # diminui a quantidade de elementos da fila
        self.size -= 1

        # iremos retornar apenas o dado do noh, mas
        # dependendo da necessidade, poderia ser
        # retornado o noh inteiro
        return data
    
    def getSize(self):
        """
        Retorna a quantidade de elementos da fila
        """
        
        return self.size

    def isEmpty(self):
        """
        Retorna True se a fila esta vazia
        """
        
        return self.front is None

    def getFront(self):
        """
        Retorna o primeiro elemento da lista sem remover
        """
        
        if self.front is None:
            print("Pilha vazia")
            return None

        # iremos retornar apenas o dado do noh, mas
        # dependendo da necessidade, poderia ser
        # retornado o noh inteiro
        return self.front.data

    def clear(self):
        """
        Limpa a fila
        """
        
        while not self.isEmpty():
            data = self.dequeue()
            
    def __str__(self):
        """
        Retorna uma string com as informacoes da fila
        quando o objeto e chamado dentro de um print() 
        ou dentro de um str(). 
        """

        # cria uma nova fila auxiliar
        auxfila = Pouso()
        
        # retira os elementos da fila antiga e preenche a auxiliar
        for i in range( self.size ):
            auxfila.enqueue( self.dequeue() )
            
        # cria uma string com os elementos da fila auxiliar e
        # enquanto isso, preenche novamente a fila original
        strfila = '['
        for i in range( auxfila.size ):
            
            front = auxfila.dequeue()
            
            # preenche a fila original
            self.enqueue(front)
            
            # guarda o front em uma string
            strfila += ' ' + str(front)
            
        strfila += ' ]'
        
        return strfila
        
class Decolar:
  """
  Fila dinamica
  """

  def __init__(self, data  = None):
      self.front = None
      self.rear = None
      self.size = 0
      
      # se na criacao da fila, um dado ja for passado
      # usa a funcao enqueue para adicionar esse dado
      if data is not None:
          self.enqueue(data)

  def enqueue(self, data):
      """
      Adiciona um elemento no final da fila
      """

      # cria um novo noh com o dado informado, mas que 
      # nao aponta para nenhum outro, ja que sera o ultimo da fila
      tempNode = Node(data)
          
      # se a fila esta vazia, o element rear
      # ira receber o novo noh.
      # Nesse caso,o elemento front devera apontar para 
      # o mesmo noh do elemento rear
      if self.rear is None:
          self.rear = tempNode
          self.front = self.rear
          
      else:
          
          # o noh rear sera substituido pelo novo noh e, por isso,
          # deve apontar para o novo noh
          self.rear.next = tempNode
          
          # o noh rear aponta para o novo noh
          self.rear = tempNode
      
      self.size += 1

  def dequeue(self):
      """
      Retorna e remove o elemento no inicio da fila
      """
      
      if self.size == 0:
          print("Fila vazia")
          return None
      
      # pega o dado do elemento front atual
      data = self.front.data
      
      # o novo elemento front sera o noh que o 
      # elemento front que esta sendo removido estava apontando antes
      self.front = self.front.next
      
      # caso o novo elemento front seja None (ou seja, a fila ficou vazia) 
      # o elemento rear tambem deve ser setado como none
      if self.front is None:
          self.rear = None
      
      # diminui a quantidade de elementos da fila
      self.size -= 1

      # iremos retornar apenas o dado do noh, mas
      # dependendo da necessidade, poderia ser
      # retornado o noh inteiro
      return data
  
  def getSize(self):
      """
      Retorna a quantidade de elementos da fila
      """
      
      return self.size

  def isEmpty(self):
      """
      Retorna True se a fila esta vazia
      """
      
      return self.front is None

  def getFront(self):
      """
      Retorna o primeiro elemento da lista sem remover
      """
      
      if self.front is None:
          print("Pilha vazia")
          return None

      # iremos retornar apenas o dado do noh, mas
      # dependendo da necessidade, poderia ser
      # retornado o noh inteiro
      return self.front.data

  def clear(self):
      """
      Limpa a fila
      """
      
      while not self.isEmpty():
          data = self.dequeue()
          
  def __str__(self):
      """
      Retorna uma string com as informacoes da fila
      quando o objeto e chamado dentro de um print() 
      ou dentro de um str(). 
      """

      # cria uma nova fila auxiliar
      auxfila = Decolar()
      
      # retira os elementos da fila antiga e preenche a auxiliar
      for i in range( self.size ):
          auxfila.enqueue( self.dequeue() )
          
      # cria uma string com os elementos da fila auxiliar e
      # enquanto isso, preenche novamente a fila original
      strfila = '['
      for i in range( auxfila.size ):
          
          front = auxfila.dequeue()
          
          # preenche a fila original
          self.enqueue(front)
          
          # guarda o front em uma string
          strfila += ' ' + str(front)
          
      strfila += ' ]'
      
      return strfila

import random

class Aeroporto:
    def __init__(self):
      """
      inicializa as classes pouso e decolagem
      e seus elementos auxiliares
      """
      self.pista_pouso = Pouso()
      self.pousos_completados = 0
      self.tempo_pouso = 0
      self.tempo_total_pouso = 0

      self.pista_decolagem = Decolar()
      self.decolagens_completadas = 0
      self.tempo_decolagem = 0
      self.tempo_total_decolagem = 0

    """
    verifica o tipo de operacao
    """
    def solicitar_pista(self, tipo):
      if tipo == "decolagem":
        self.pista_decolagem.enqueue(tipo)

      elif tipo == "pouso":
        self.pista_pouso.enqueue(tipo)

    """
    o processo principal onde a analize e feita
    """
    def solicitacoes(self):
      for tempo in range(120):

        if tempo % 5 == 0:
          """
          funcao random para nos dar um elemento aleatorio
          para fazer o texte
          """
          if random.random() < 0.5:
            self.solicitar_pista("pouso")
          else:
            self.solicitar_pista("decolagem")
        
        if self.pista_pouso:
          self.tempo_pouso += 1
          self.tempo_total_pouso += 1
          if self.tempo_pouso >= 15:
            self.pista_pouso.dequeue()
            self.pousos_completados += 1
            self.tempo_pouso = 0
            self.tempo_total_pouso += 1

        if self.pista_decolagem:
          self.tempo_decolagem += 1
          self.tempo_total_decolagem += 1
          if self.tempo_decolagem >= 15:
            self.pista_decolagem.dequeue()
            self.decolagens_completadas += 1
            self.tempo_decolagem = 0
            self.tempo_total_decolagem += 1

      media_pouso = 0
      media_decolagem = 0

      if aeroporto.pousos_completados > 0:
          media_pouso = aeroporto.tempo_total_pouso / aeroporto.pousos_completados

      if aeroporto.decolagens_completadas > 0:
          media_decolagem = aeroporto.tempo_total_decolagem / aeroporto.decolagens_completadas    
        
      """
      saida
      """
      print("Conteúdo final da fila de pouso: ", self.pista_pouso)
      print("Conteúdo final da fila de decolagem: ", self.pista_decolagem)
      print("Numero total de pousos: ", self.pousos_completados)
      print("Numero total de decolagens: ", self.decolagens_completadas)
      print("Média de minutos gastos em pousos:", media_pouso)
      print("Média de minutos gastos em decolagens:", media_decolagem)    
      
aeroporto = Aeroporto()
aeroporto.solicitacoes()



