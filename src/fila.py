
class Node:
    """
    Noh de uma fila dinamica
    """
    def __init__(self, data = None, next = None):
        self.data = data
        self.next = next

class Fila:
    """
    Fila dinamica
    """

    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0
        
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
        auxfila = Fila()
        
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

"""
fila que sera usada para auxiliar no processo
"""
class FilaAux:
    """
    Fila dinamica
    """

    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0
        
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
        auxfila = Fila()
        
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

"""
fila onde os dados da fila original salvos temporariamente
"""
class FilaSalva:
    """
    Fila dinamica
    """

    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0
        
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
        auxfila = Fila()
        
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

class Pilha:
    """
    Pilha dinamica
    """
    
    def __init__(self):
        self.head = None
        self.tamanho = 0

    def push(self, data):
        """
        Adiciona um elemento no topo da pilha
        """
        
        # se a pilha esta vazia, o element head
        # ira receber o novo noh. Mas, ele ira apontar
        # para None, pois nao existia nenhum noh antes
        if self.head is None:
            self.head = Node(data)
            
        else:
            
            # Cria um novo noh com o dado informado e que sera usado como novo topo. 
            # Esse novo noh ira apontar para o noh que era o topo antes
            temp = Node(data, self.head)
            
            # substitui o topo pelo novo noh
            self.head = temp
        
        self.tamanho += 1

    def pop(self):
        """
        Retorna e remove o elemento do topo da pilha
        """
        
        if self.head is None:
            print("Pilha vazia")
            return None
        
        data = self.head.data
        self.head = self.head.next
        
        self.tamanho -= 1

        # iremos retornar apenas o dado do noh, mas
        # dependendo da necessidade, poderia ser
        # retornado o no inteiro
        return data
    
    def size(self):
        """
        Retorna a quantidade de elementos da pilha
        """
        
        return self.tamanho

    def isEmpty(self):
        """
        Retorna True se a pilha esta vazia
        """
        
        return self.head is None

    def getTop(self):
        """
        Retorna o topo da pilha sem remover
        """
        
        if self.head is None:
            print("Pilha vazia")
            return None

        # iremos retornar apenas o dado do noh, mas
        # dependendo da necessidade, poderia ser
        # retornado o no inteiro
        return self.head.data
            
    def clear(self):
        """
        Limpa a pilha
        """
        
        while not self.isEmpty():
            data = self.pop()
            
    def __str__(self):
        """
        Retorna uma string com as informacoes da pilha
        quando o objeto e chamado dentro de um print() 
        ou dentro de um str(). 
        """
        # cria uma nova pilha auxiliar
        auxPilha = Pilha()
        
        # retira os elementos da pilha antiga e preenche a auxiliar
        # com isso, a auxiliar sera preenchida em ordem reversa
        while not self.isEmpty():
            data = self.pop()
            auxPilha.push( data )
            
            
            
        # cria uma string com os elementos da pilha auxiliar e
        # enquanto isso, preenche novamente a pilha original
        strPilha = '['
        while not auxPilha.isEmpty():
            
            top = auxPilha.pop()
            
            # preenche a pilha original
            self.push(top)
            
            # guarda o top em uma string
            strPilha += ' ' + str(top)
            
        strPilha += ' ]'
        
        return strPilha

"""
Pilha com a funcao de ajudar no processamento
"""
class PilhaAux:
    """
    Pilha dinamica
    """
    
    def __init__(self):
        self.head = None
        self.tamanho = 0

    def push(self, data):
        """
        Adiciona um elemento no topo da pilha
        """
        
        # se a pilha esta vazia, o element head
        # ira receber o novo noh. Mas, ele ira apontar
        # para None, pois nao existia nenhum noh antes
        if self.head is None:
            self.head = Node(data)
            
        else:
            
            # Cria um novo noh com o dado informado e que sera usado como novo topo. 
            # Esse novo noh ira apontar para o noh que era o topo antes
            temp = Node(data, self.head)
            
            # substitui o topo pelo novo noh
            self.head = temp
        
        self.tamanho += 1

    def pop(self):
        """
        Retorna e remove o elemento do topo da pilha
        """
        
        if self.head is None:
            print("Pilha vazia")
            return None
        
        data = self.head.data
        self.head = self.head.next
        
        self.tamanho -= 1

        # iremos retornar apenas o dado do noh, mas
        # dependendo da necessidade, poderia ser
        # retornado o no inteiro
        return data
    
    def size(self):
        """
        Retorna a quantidade de elementos da pilha
        """
        
        return self.tamanho

    def isEmpty(self):
        """
        Retorna True se a pilha esta vazia
        """
        
        return self.head is None

    def getTop(self):
        """
        Retorna o topo da pilha sem remover
        """
        
        if self.head is None:
            print("Pilha vazia")
            return None

        # iremos retornar apenas o dado do noh, mas
        # dependendo da necessidade, poderia ser
        # retornado o no inteiro
        return self.head.data
            
    def clear(self):
        """
        Limpa a pilha
        """
        
        while not self.isEmpty():
            data = self.pop()
            
    def __str__(self):
        """
        Retorna uma string com as informacoes da pilha
        quando o objeto e chamado dentro de um print() 
        ou dentro de um str(). 
        """
        # cria uma nova pilha auxiliar
        auxPilha = Pilha()
        
        # retira os elementos da pilha antiga e preenche a auxiliar
        # com isso, a auxiliar sera preenchida em ordem reversa
        while not self.isEmpty():
            data = self.pop()
            auxPilha.push( data )
            
            
            
        # cria uma string com os elementos da pilha auxiliar e
        # enquanto isso, preenche novamente a pilha original
        strPilha = '['
        while not auxPilha.isEmpty():
            
            top = auxPilha.pop()
            
            # preenche a pilha original
            self.push(top)
            
            # guarda o top em uma string
            strPilha += ' ' + str(top)
            
        strPilha += ' ]'
        
        return strPilha

"""
pilha onde sera salvo temporariamente os dados da pilha original
""" 
class PilhaSalva:
    """
    Pilha dinamica
    """
    
    def __init__(self):
        self.head = None
        self.tamanho = 0

    def push(self, data):
        """
        Adiciona um elemento no topo da pilha
        """
        
        # se a pilha esta vazia, o element head
        # ira receber o novo noh. Mas, ele ira apontar
        # para None, pois nao existia nenhum noh antes
        if self.head is None:
            self.head = Node(data)
            
        else:
            
            # Cria um novo noh com o dado informado e que sera usado como novo topo. 
            # Esse novo noh ira apontar para o noh que era o topo antes
            temp = Node(data, self.head)
            
            # substitui o topo pelo novo noh
            self.head = temp
        
        self.tamanho += 1

    def pop(self):
        """
        Retorna e remove o elemento do topo da pilha
        """
        
        if self.head is None:
            print("Pilha vazia")
            return None
        
        data = self.head.data
        self.head = self.head.next
        
        self.tamanho -= 1

        # iremos retornar apenas o dado do noh, mas
        # dependendo da necessidade, poderia ser
        # retornado o no inteiro
        return data
    
    def size(self):
        """
        Retorna a quantidade de elementos da pilha
        """
        
        return self.tamanho

    def isEmpty(self):
        """
        Retorna True se a pilha esta vazia
        """
        
        return self.head is None

    def getTop(self):
        """
        Retorna o topo da pilha sem remover
        """
        
        if self.head is None:
            print("Pilha vazia")
            return None

        # iremos retornar apenas o dado do noh, mas
        # dependendo da necessidade, poderia ser
        # retornado o no inteiro
        return self.head.data
            
    def clear(self):
        """
        Limpa a pilha
        """
        
        while not self.isEmpty():
            data = self.pop()
            
    def __str__(self):
        """
        Retorna uma string com as informacoes da pilha
        quando o objeto e chamado dentro de um print() 
        ou dentro de um str(). 
        """
        # cria uma nova pilha auxiliar
        auxPilha = Pilha()
        
        # retira os elementos da pilha antiga e preenche a auxiliar
        # com isso, a auxiliar sera preenchida em ordem reversa
        while not self.isEmpty():
            data = self.pop()
            auxPilha.push( data )
            
            
            
        # cria uma string com os elementos da pilha auxiliar e
        # enquanto isso, preenche novamente a pilha original
        strPilha = '['
        while not auxPilha.isEmpty():
            
            top = auxPilha.pop()
            
            # preenche a pilha original
            self.push(top)
            
            # guarda o top em uma string
            strPilha += ' ' + str(top)
            
        strPilha += ' ]'
        
        return strPilha

"""
a fila reversa funciona como uma pilha justamente para pegar os elementos na ordem inverca
"""
class FilaReversa:
    """
    Pilha dinamica
    """
    
    def __init__(self):
        self.head = None
        self.tamanho = 0

    def push(self, data):
        """
        Adiciona um elemento no topo da pilha
        """
        
        # se a pilha esta vazia, o element head
        # ira receber o novo noh. Mas, ele ira apontar
        # para None, pois nao existia nenhum noh antes
        if self.head is None:
            self.head = Node(data)
            
        else:
            
            # Cria um novo noh com o dado informado e que sera usado como novo topo. 
            # Esse novo noh ira apontar para o noh que era o topo antes
            temp = Node(data, self.head)
            
            # substitui o topo pelo novo noh
            self.head = temp
        
        self.tamanho += 1

    def pop(self):
        """
        Retorna e remove o elemento do topo da pilha
        """
        
        if self.head is None:
            print("Pilha vazia")
            return None
        
        data = self.head.data
        self.head = self.head.next
        
        self.tamanho -= 1

        # iremos retornar apenas o dado do noh, mas
        # dependendo da necessidade, poderia ser
        # retornado o no inteiro
        return data
    
    def size(self):
        """
        Retorna a quantidade de elementos da pilha
        """
        
        return self.tamanho

    def isEmpty(self):
        """
        Retorna True se a pilha esta vazia
        """
        
        return self.head is None

    def getTop(self):
        """
        Retorna o topo da pilha sem remover
        """
        
        if self.head is None:
            print("Pilha vazia")
            return None

        # iremos retornar apenas o dado do noh, mas
        # dependendo da necessidade, poderia ser
        # retornado o no inteiro
        return self.head.data
            
    def clear(self):
        """
        Limpa a pilha
        """
        
        while not self.isEmpty():
            data = self.pop()
            
    def __str__(self):
        """
        Retorna uma string com as informacoes da pilha
        quando o objeto e chamado dentro de um print() 
        ou dentro de um str(). 
        """
        # cria uma nova pilha auxiliar
        auxPilha = Pilha()
        
        # retira os elementos da pilha antiga e preenche a auxiliar
        # com isso, a auxiliar sera preenchida em ordem reversa
        while not self.isEmpty():
            data = self.pop()
            auxPilha.push( data )
            
            
            
        # cria uma string com os elementos da pilha auxiliar e
        # enquanto isso, preenche novamente a pilha original
        strPilha = '['
        while not auxPilha.isEmpty():
            
            top = auxPilha.pop()
            
            # preenche a pilha original
            self.push(top)
            
            # guarda o top em uma string
            strPilha += ' ' + str(top)
            
        strPilha += ' ]'
        
        return strPilha

"""
funcao principal onde o processo sera relizado
"""
def compara(fila, pilha):

    """
    inicializacao da das classes
    """
    pilhaAux = PilhaAux()
    pilhaSalva = PilhaSalva()

    filaAux = FilaAux()
    filaSalva = FilaSalva()
    filaReversa = FilaReversa()

    """
    verica se o tamanhos da fila e pilha
    se tiverem tamanhos diferentes ja sabemos
    que nao sao iguais
    """
    if pilha.size() != fila.getSize():
        print("tamanhos diferentes")
        return False

    """
    com base no tamanho da pilha seram manibulados os dados
    """
    for i in range( pilha.size() ):

        """
        os itens da fila sao armazenados um por vez
        no item e colocado nas outras filas
        """
        item2 = fila.dequeue()
        filaAux.enqueue(item2)
        filaReversa.push(item2)
        filaSalva.enqueue(item2)
        fila.enqueue(filaSalva.dequeue())
        
    for  i in range( pilha.size() ):
      
      """
      no aux1 sao salvos os elementos da pilha original
      """
      aux1 = pilha.pop()
      pilhaSalva.push(aux1)
      pilha.push(pilhaSalva.pop())
      """
      nos aux e aux3 sao salvos os elementos
      da  filaAux e filaReversa
      """
      aux2 = filaAux.dequeue()
      aux3 = filaReversa.pop()

      """
      com parando os elementos da pilha com filaAux e filaReversa
      observa-se que apesar do elementos de filaAux e filaReversa
      sao os mesmos e estao na mesma ordem, mas
      aux3 pega os elementos a partir do final
      """
      if aux1 != aux2 and aux1 != aux3:
        print("fila e pilha sao diferentes")
        return False      

    print("fila e pilha sao iguais")
    return True


if __name__ == "__main__":
    
    # testando a fila
    fila = Fila()
    pilha = Pilha()

    fila.enqueue(5)
    pilha.push(1)
    fila.enqueue(1)
    pilha.push(5)

    print(fila)
    print(pilha)

    compara(fila, pilha)

    print(fila)
    print(pilha)

    fila.clear()
    pilha.clear()

    print("----------")

    fila.enqueue(1)
    pilha.push(1)
    fila.enqueue(5)
    pilha.push(5)

    print(fila)
    print(pilha)

    compara(fila, pilha)

    print(fila)
    print(pilha)

    fila.clear()
    pilha.clear()

    print("----------")

    fila.enqueue(1)
    pilha.push(3)
    fila.enqueue(8)
    pilha.push(5)

    print(fila)
    print(pilha)

    compara(fila, pilha)

    print(fila)
    print(pilha)
    



##########################################################################