class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class Deque:
    """
    Deque (fila dupla) dinâmico
    """
    
    def __init__(self):
        
        self.front = None
        self.rear = None
        self.size = 0
            
    def isEmpty(self):
        
        if self.size == 0:
            return True
        else:
            return False
        
    def enqueueRear(self,valor):
        """
        Insere um elemento no final da fila
        """
        
        noh = Node( valor )
        
        if self.size==0:
            self.front = noh
            self.rear = noh
        
        else:
            self.rear.next = noh
            self.rear = noh
         
        # aumenta a qtd. de elementos da fila
        self.size += 1 
        
    def enqueueFront(self,valor):
        """
        Insere um elemento no inicio da fila
        """
        
        # cria um novo nó
        noh = Node(valor)
        
        if self.isEmpty():
            self.front = noh
            self.rear = noh
            
        else:
            
            noh.next = self.front
            
            self.front = noh

        # aumenta a qtd. de elementos da fila            
        self.size += 1
            
        
    def dequeueFront(self):
        """
        Elimina o primeiro elemento
        """
        
        if self.isEmpty():
            print('Erro. Underflow')
            return None
        else:
            
            nohAExcluir = self.front
            
            # retorna o valor
            valor = nohAExcluir.data
            
            # atualiza quem está na frente
            self.front = nohAExcluir.next
            
            # diminui o numero de elementos
            self.size -= 1
            
            # deleta o noh da memoria
            del nohAExcluir
            
            return valor
        
    def dequeueRear(self):
        """
        Elimina o ultimo elemento
        """
        
        if self.isEmpty():
            print('\nErro. Underflow')
            return None
            
        nohAExcluir = self.rear
        
        # retorna o valor
        valor = nohAExcluir.data
        
        # se o deque tiver tamanho 1, ao excluir o noh, ele ficara vazio
        if self.size==1:
            self.front = None
            self.rear = None
        else:
            # atualiza quem esta atras. Precisa tambem atualizar o next do no que sera o novo rear.
            # o unico jeito de achar o noh que sera o novo rear, eh percorrendo toda a fila
            nohAux = self.front
            novoRear = None 
            
            # Percorre a fila ate achar o elemento anterior ao rear. 
            # O laco para quando achar o rear, isto eh, um next igual ao None.
            while nohAux.next is not None:
                novoRear = nohAux
                nohAux = nohAux.next
                
            # troca o rear
            self.rear = novoRear
            
        # diminui o numero de elementos
        self.size -= 1
    
        # deleta o noh da memoria            
        del nohAExcluir
        
        return valor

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

    def getRear(self):
        """
        Retorna o ultimo elemento da lista sem remover
        """
        
        if self.rear is None:
            print("Pilha vazia")
            return None

        # iremos retornar apenas o dado do noh, mas
        # dependendo da necessidade, poderia ser
        # retornado o noh inteiro
        return self.rear.data
        
    def getSize(self):
        """
        Retorna o tamanho da lista
        """
        
        return self.size
    
    def clear(self):
        """
        Apaga o deque
        """

        while not self.isEmpty():
            self.dequeueFront()
            
    
    def __str__(self):
          
        # fila auxiliar para imprimir a fila original
        dequeAux = Deque()
        
        # string que ira guardar os valores
        info = '[ '
        
        while not self.isEmpty():
            
            valor = self.dequeueFront()
            
            # insere na fila auxiliar
            dequeAux.enqueueRear( valor )
            
            info = info + ' ' + str(valor)
        
        info = info + ' ]'
        
        # laço para recuperar a fila 
        while not dequeAux.isEmpty():
            
            valor = dequeAux.dequeueFront()
            self.enqueueRear(valor)
            
        return info

class Resultado:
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
        auxfila = Resultado()
        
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

class Level:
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
        auxfila = Level()
        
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

class TreeNode:
    def __init__(self, value):
        self.val = value
        self.left = None
        self.right = None


def primeira_busca(root):
    if not root:
        return []

    resultado = Resultado()
    deque = Deque()
    deque.enqueueRear(root)

    while not deque.isEmpty():
        level = Level()
        levelsize = deque.getSize()

        for _ in range(levelsize):
            node = deque.dequeueFront()
            level.enqueue(node.val)

            if node.left:
                deque.enqueueRear(node.left)

            if node.right:
                deque.enqueueRear(node.right)

        resultado.enqueue(level)

    return resultado

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(7)
root.left.right = TreeNode(8)
root.right.right = TreeNode(9)

result = primeira_busca(root)
print(result)


