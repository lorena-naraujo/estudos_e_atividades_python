'''Crie uma classe chamada Treino que tenha:

atributos: nome e duracao (em minutos)

um construtor (__init__)

método iniciar() → imprime que o treino começou

método finalizar() → imprime que o treino terminou

método resumo() → mostra nome e duração do treino''' 


class Treino:#Criando a classe Treino 

    def __init__(self,nome,duracao_em_minutos):#Criando o construtor da classe Treino

        self.nome = nome  #Definindo o atributo nome
        self.duracao_em_minutos = duracao_em_minutos  #Definindo o atributo duracao_em_minutos

    def iniciar(self):#Criando o método iniciar
       print(f"O treino de {self.nome} começou!")  #Imprimindo a mensagem que o treino começou

    def finalizar(self):#Criando o método finalizar
        print(f"O treino de {self.nome} terminou!")  #Imprimindo a mensagem que o treino terminou

    def resumo(self):#Criando o método resumo
        print(f"Resumo do treino:\n Treino Realizado: {self.nome}, Duração: {self.duracao_em_minutos} minutos")  #Imprimindo o resumo do treino

    #Criando um objeto da classe Treino

treino1 = Treino("Jiu Jitsu", 120) #Instanciando a classe Treino para criar um objeto chamado treino1

treino1.iniciar()  #Chamando o método iniciar
treino1.finalizar()  #Chamando o método finalizar
treino1.resumo()  #Chamando o método resumo


