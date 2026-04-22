# Estruturas de Dados em Python

Projeto com implementações de estruturas de dados clássicas em Python.

## Conteúdo
- Pilha
- Fila
- Deque
- Árvores binárias
- Busca em largura
- Recursão

## arvore
Implementação de busca em largura em uma árvore binária.

## compare_arvore
uma função recursiva chamada **ComparaArvores** que receba duas árvores e compara se são iguais.

se árvores são iguais caso elas tenham exatamente a mesma estrutura e os mesmos valores armazenados exatamente nos mesmos nós.

## deque_dinamico
uma estrutura de dados que é ao mesmo tempo uma pilha e fila dinâmica usando um deque dinâmico. implementando todos os métodos de uma fila e de um pilha dinâmica na estrutura aproveitando tudo o que for possível do deque. 

## fila

Escreva uma função chamada **compara** que receba como parâmetro uma pilha e uma fila. Ela deve retornar True caso as duas estruturas passadas como parâmetro sejam iguais e False caso contrário. Um pilha e uma fila são consideradas iguais tanto quando os elementos estão na mesma ordem ou em ordem contrária. Por exemplo, a pilha A=[0,1,2,3,4] é igual as filas B = [0,1,2,3,4] e C = [4,3,2,1,0].

- Você deve garantir que ao final da função, a pilha e fila passadas como parâmetro estejam intactas, isto é, como os mesmos valores passados como entrada. 

## pilha

um programa onde o cliente utiliza o tipo abstrato de dados Pilha para simular uma sessão com um caixa de banco. Contrariando à maioria dos bancos,este o último cliente a chegar será sempre o primeiro a ser obtido.

classes que representem informações sobre um cliente do banco e uma transação. Para cada cliente é armazenado um nome, saldo na conta corrente e uma referência à transação. Para cada transação, é armazenado o tipo de transação (depósito ou retirada) e o valor da transação.

Após cada cinco clientes serem processados, é exibido o tamanho da pilha e o nome do próximo cliente a ser atendido.

## similacao_aeroporto

um programa que simula a operação de um aeroporto movimentado que possui apenas duas pistas para controlar pouso e decolagem. supondo que cada pouso ou decolagem leva 15 minutos para ser completamente realizado. Uma solicitação de pista é efetuada a cada intervalo de 5 minutos, e a probabilidade de uma solicitação de um pouso é a mesma de uma decolagem. A prioridade é dada às aeronaves que solicitam pouso. Se uma solicitação não puder ser atendida, ela é acrescentada à fila de pouso ou decolagem.

o programa simula 120 minutos de atividade do aeroporto. Cada solicitação de liberação de pista tem o controle da hora do pedido a ser acrescentada à fila apropriada. A saída do programa inclui o conteúdo final da fila, o número de pousos e decolagens completados e o número médio de minutos gastos em cada fila.

## Treepath

Modifique a árvore binária de busca ensinada nesta disciplina e dê o nome de **TreePath**. Acrescente nessa árvore um método chamado **caminhos**. Esse método deve preencher um objeto da lista duplamente ligada fornecida junto com este notebook com a soma do valores dos nós que estão no caminho de cada um dos nós folhas até a raiz da árvore. Por exemplo, considere a árvore apresentada abaixo:

```
            ___________61___________
           |                        |
       ____34_____              ____67____
      |           |            |          |    
      19__        50__      __66        __94__
          |           |    |           |      |  
         20           55   64          70     95
```

Se a árvore acima fosse apresentada como entrada, o método **caminhos** deveria retornar uma lista duplamente ligada com os seguintes valores: [134, 200, 258, 292, 317], que é formada pelas seguites somas: [61+34+19+20, 61+34+50+55, 61+67+66+64, 61+67+94+70, 61+67+94+95].