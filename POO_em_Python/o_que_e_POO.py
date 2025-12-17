#PROGRAMAÇÃO ORIENTADA A OBJETOS (POO) EM PYTHON
'''
Python é uma linguagem de programação que suporta múltiplos paradigmas, incluindo a Programação Orientada a 
Objetos (POO). A POO é um paradigma de programação que utiliza "objetos" para representar dados e 
funcionalidades.
'''


#Vantagens da POO:
'''
1. Reutilização de Código: A POO permite a criação de classes que podem ser reutilizadas em diferentes partes
 do programa ou em diferentes projetos.
2. Organização: A POO ajuda a organizar o código em torno de objetos, tornando-o mais fácil de entender e 
manter.
3. Encapsulamento: A POO permite esconder os detalhes internos de um objeto, expondo apenas o que é necessário
 para o uso externo.
4. Herança: A POO permite criar novas classes baseadas em classes existentes, facilitando a extensão e
 modificação do código.
5. Polimorfismo: A POO permite que diferentes classes sejam tratadas de maneira similar, facilitando a
 interoperabilidade entre diferentes partes do código.
6. Modelagem do Mundo Real: A POO facilita a modelagem de sistemas complexos, representando entidades do mundo
 real como objetos com atributos e comportamentos.
'''


#Classe

'''Uma classe é um molde ou uma estrutura que define as características e comportamentos de um objeto.'''

class Instrumentista: #o nome da classe começa com letra maiúscula por convenção
    pass


#Objeto

'''Um objeto é uma instância de uma classe, representando uma entidade específica com atributos e
 comportamentos'''

musicista = Instrumentista() #instanciando a classe Instrumentista para criar um objeto chamado musicista(construtor padrão)


#Atributos

'''Atributos são as características ou propriedades de um objeto.'''

'''
self.musico = "Ava" #definindo um atributo chamado musico
self.instrumento = "Violão" #definindo um atributo chamado instrumento
self.musica_especial = "Hallelujah" #definindo um atributo chamado musica_especial'''


#Métodos

'''Métodos são as funções ou comportamentos associados a um objeto.'''

def __init__(self,musico,instrumento,musica_especial): #criando um método chamado tocar
    pass


#Herança

'''Herança é um mecanismo que permite criar novas classes baseadas em classes existentes, facilitando a
 extensão e modificação do código.'''

class Musicistas_Banda_Nacional_de_Musica(Instrumentista): #criando uma classe filha que herda da classe Instrumentista
    pass


#Encapsulamento

'''Encapsulamento é o conceito de esconder os detalhes internos de um objeto, expondo apenas o que é necessário
 para o uso externo.'''

''''self.__musica_especial = "" #definindo um atributo privado chamado musica_especial'''


#Polimorfismo

'''Polimorfismo é a capacidade de diferentes classes serem tratadas de maneira similar, facilitando a
 interoperabilidade entre diferentes partes do código.'''

def tocar(self): #método tocar na classe Instrumentista
    pass

def tocar(self): #método tocar na classe Musicistas_Banda_Nacional_de_Musica
    pass





