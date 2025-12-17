'''Crie uma classe chamada Musica que tenha:

atributos: titulo e artista

um método tocar() que imprime algo como:
"Tocando: título - artista"

Depois:

crie duas músicas

chame o método tocar() para cada uma'''


class Musica: #Criando a classe Musica
   
   def __init__(self,titulo,artista):  #Criando o construtor da classe Musica
      
      self.titulo = titulo  #Definindo o atributo titulo
      self.artista = artista  #Definindo o atributo artista

   def tocar(self):  #Criando o método tocar
         
         print(f"Tocando:{self.titulo} - {self.artista}")  #Imprimindo a mensagem com o título e o artista

#Criando duas músicas

musica1 = Musica("Risk", "Gracie Abrams")
musica2 = Musica("Experience", "Ludovico Einaudi")

#Chamando o método tocar() para cada música

musica1.tocar()
musica2.tocar()