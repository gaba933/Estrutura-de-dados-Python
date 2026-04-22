################# ESCREVA SEU CÓDIGO AQUI  ###############################
class Node:
    """
    Noh de uma fila dinamica
    """
    def __init__(self, data = None, next = None, prev=None):
        self.data = data
        self.next = next
        """
        e adicionado o elemento prev q aponta pro elemento anterior
        """
        self.prev = prev

class FilaEspecial:
    """
    Fila dinamica
    """

    def __init__(self, data  = None):
        self.topo = None
        self.base = None
        self.size = 0
        
        # se na criacao da fila, um dado ja for passado
        # usa a funcao enqueue para adicionar esse dado
        if data is not None:
            self.enqueue(data)

    def enqueue(self, data):
        """
        Adiciona um elemento segundo fila
        """

        temp = Node(data)

        if self.isEmpty():
          self.topo = temp
          self.base = self.topo

        else:
          aux = self.topo.data
          self.topo.next = temp
          self.topo = temp
          self.topo.prev = aux

        self.size += 1

    def push(self, data):
        """
        Adiciona um elemento segundo pilha
        """

        temp = Node(data)
        if self.isEmpty():
            self.topo = temp
        
        else:
            aux = self.topo.data
            self.topo.next = temp
            self.topo = temp
            self.topo.prev = aux

        self.size += 1

    def dequeue(self):
        """
        Retorna e remove o elemento do inicio como uma fila
        """
        
        if self.size == 0:
            print("Fila vazia")
            return None
        
        # pega o dado do elemento base atual
        data = self.base.data
        
        """
        o novo elemento base sera o noh que o 
        elemento base que esta sendo removido estava apontando antes
        """
        self.base = self.base.next

        """
        caso o novo elemento base seja None (ou seja, a fila ficou vazia) 
        o elemento topo tambem deve ser setado como none
        """
        if self.base is None:
            self.topo = None
        
        # diminui a quantidade de elementos da fila
        self.size -= 1

        """
        iremos retornar apenas o dado do noh, mas
        dependendo da necessidade, poderia ser
        retornado o noh inteiro
        """
        return data

    def pop(self):
        """
        Retorna e remove o elemento do final como uma pilha
        """

        if self.topo is None:
          print("vazio")
          return None
        
        data = self.topo.data
        self.topo = self.topo.prev

        self.size -= 1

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
        if self.size == 0:
            return True

        else:
            return False

    def getBase(self):
        """
        Retorna o primeiro elemento da lista sem remover igual uma fila
        """
        
        if self.base is None:
            print("Pilha vazia")
            return None

        """
        iremos retornar apenas o dado do noh, mas
        dependendo da necessidade, poderia ser
        retornado o noh inteiro
        """
        return self.base.data

    def getTopo(self):
        """
        Retorna o ultimo elemento da lista sem remover  igual uma pilha
        """

        if self.topo is None:
            print("vazio")
            return None
        
        return self.topo.data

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
        auxfila = FilaEspecial()
        
        # retira os elementos da fila antiga e preenche a auxiliar
        for i in range( self.size ):
            auxfila.enqueue( self.dequeue() )
            
        # cria uma string com os elementos da fila auxiliar e
        # enquanto isso, preenche novamente a fila original
        strfila = '['
        for i in range( auxfila.size ):
            
            base = auxfila.dequeue()
            
            # preenche a fila original
            self.enqueue(base)
            
            # guarda o base em uma string
            strfila += ' ' + str(base)
            
        strfila += ' ]'
        
        return strfila
        
if __name__ == "__main__":
    
    # testando a fila
    fila = FilaEspecial(10)
    
    fila.enqueue(5)
    print(fila)

    fila.push(99)
    print(fila)

    valor = fila.pop()
    print(fila)
    
    fila.enqueue(3)
    print(fila)
    
    print( 'Size: ', fila.getSize() )
    
    valor = fila.dequeue()
    print(fila)
    
    print( 'Vazia?: ', fila.isEmpty() )
    
    valor = fila.dequeue()
    print(fila)
    
    print( 'Vazia?: ', fila.isEmpty() )
    
    valor = fila.dequeue()
    print(fila)
    
    fila.enqueue(2)
    print(fila)
    
    fila.enqueue(14)
    print(fila)
    
    fila.push(99)
    print(fila)
    
    fila.clear()
    print( 'Vazia?: ', fila.isEmpty() )


##########################################################################