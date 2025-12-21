'''Crie uma classe chamada Midia que represente 3 filmes, séries e livros, com:

atributo titulo ,genero,autor, ano de lançamento 

atributo privado __avaliacao (0 a 10)

Métodos:

avaliar(nota) → só aceita notas entre 0 e 10

get_avaliacao()

descricao() → mostra título, genero e avaliação


Desafio extra:

a avaliação de midia só passa a ocorrer após a definição correta do seu tipo,ou seja,

apenas as instâncias de Filme, Serie ou Livro podem ser avaliadas;

caso seja filme ou livro,exibir ano de lancçamento na descrição;

se for serie ,exibir ano de lançamento se tiver sido finalizada e em produção caso contrário


Atributos adicionais:

Filmes(duracao em minutos, diretor,classificação indicativa[livre,10,12,14,16,18,20]))

Livros(numeros de páginas, editora, isbn)

Series(numero de temporadas, numero de episódios, diretor,status ("em produção" ou "finalizada"[ano de lançamento])"))
'''


class Midia: #classe Midia que representa um filme,serie ou livro

    def __init__(self,titulo,autor,genero,ano_lancamento):#construtor da classe
        self.titulo = titulo #atributo titulo
        self.autor = autor #atributo autor 
        self.genero = genero #atributo genero
        self.ano_lancamento = ano_lancamento #atributo ano de lançamento
        self.__avaliacao = None #atributo privado avaliacao


    def avaliar(self,nota): #método avaliar

         #Desafio extra: só permitir avaliação para subclasses específicas

        if not isinstance(self, (Filme, Livro, Serie)):
            print("Não é possível avaliar uma mídia genérica. Crie uma instância de Filme, Livro ou Série.")
            return  # Sai do método sem alterar a avaliação

        if 0 <= nota <= 10: #verifica se a nota está entre 0 e 10
            self.__avaliacao = nota #atribui a nota ao atributo privado avaliacao
        else:
            print("Nota inválida. Por favor, insira uma nota entre 0 e 10.") #mensagem de erro para nota inválida


    def get_avaliacao(self): #método get_avaliacao
        return self.__avaliacao #retorna a avaliação privada
       

    def descricao(self): #método descricao

        #verifica se a avaliação foi feita

        aval = self.__avaliacao if self.__avaliacao is not None else "Não avaliada"
        print(f"Título: {self.titulo}, Gênero: {self.genero}, Avaliação: {aval}")
    

 #Classe Intermediaria MidiaAudiovisual que herda de Midia + atributo diretor

class MidiaAudiovisual(Midia):

    def __init__(self,titulo,autor,genero,ano_lancamento,diretor):#construtor da classe MidiaAudiovisual
        super().__init__(titulo,autor,genero,ano_lancamento) #Chamando o construtor da classe pai Midia
        self.diretor = diretor #Atributo diretor    
    

 #Criando classe filha filme

class Filme(MidiaAudiovisual):

#Inicializando o construtor da classe Filme, que herda os atributos da classe Midia, e adiciona novos atributos específicos para filmes

    def __init__(self,titulo,autor,genero,ano_lancamento,duracao_minutos,diretor,classificacao_indicativa):#construtor da classe Filme
        super().__init__(titulo,autor,genero,ano_lancamento,diretor) #Chamando o construtor da classe pai MidiaAudiovisual

        #Atributos adicionais da classe Filme

        self.duracao_minutos = duracao_minutos 
        self.classificacao_indicativa = classificacao_indicativa 

    #Descrição do filme incluindo ano de lançamento

    def descricao(self):
        aval = self.get_avaliacao() if self.get_avaliacao() is not None else "Não avaliado"
        print(
            f"Filme:{self.titulo}\n"
            f"Autor:{self.autor}\n"
            f"Gênero: {self.genero}\n"
            f"Ano: {self.ano_lancamento}\n"
            f"Avaliação: {aval}\n"
            f"Diretor: {self.diretor}\n"
            f"Classificação Indicativa: {self.classificacao_indicativa}\n"
            f"Duração: {self.duracao_minutos} minutos\n"
        )

#Criando classe filha livro 

class Livro(Midia):

#Inicializando o construtor da classe Livro, que herda os atributos da classe Midia, e adiciona novos atributos específicos para livros

    def __init__(self,titulo,autor,genero,ano_lancamento,numeros_paginas,editora,isbn):#construtor da classe Livro
        super().__init__(titulo,autor,genero,ano_lancamento) #Chamando o construtor da classe pai Midia

        #Atributos adicionais da classe Livro

        self.numeros_paginas = numeros_paginas
        self.editora = editora
        self.isbn = isbn

#Descrição do livro incluindo ano de lançamento

    def descricao(self):
        aval = self.get_avaliacao() if self.get_avaliacao() is not None else "Não avaliado"
        print(
            f"Livro: {self.titulo}\n"
            f"Autor: {self.autor}\n"
            f"Gênero: {self.genero}\n"
            f"Ano: {self.ano_lancamento}\n"
            f"Avaliação: {aval}\n"
            f"Editora: {self.editora}\n"
            f"ISBN: {self.isbn}\n"
            f"Páginas: {self.numeros_paginas}\n"
        )


#Criando classe filha série

class Serie(MidiaAudiovisual):
    #Inicializando o construtor da classe Serie, que herda os atributos da classe Midia, e adiciona novos atributos específicos para séries

    def __init__(self,titulo,autor,genero,ano_lancamento,numero_temporadas,numero_episodios,diretor,status):#construtor da classe Serie
        super().__init__(titulo,autor,genero,ano_lancamento,diretor) #Chamando o construtor da classe pai MidiaAudiovisual

        #Atributos adicionais da classe Serie

        self.numero_temporadas = numero_temporadas
        self.numero_episodios = numero_episodios    
        self.status = status

    #Descrição da série incluindo status

    def descricao(self):
        aval = self.get_avaliacao() if self.get_avaliacao() is not None else "Não avaliado"
        status_info = (
            f"Ano: {self.ano_lancamento}" if self.status == "Finalizada" else "Em produção"
        )
        print(
            f"Série: {self.titulo}\n"
            f"Autor: {self.autor}\n"
            f"Diretor: {self.diretor}\n"
            f"Gênero: {self.genero}\n"
            f"Status: {self.status}\n"
            f"Avaliação: {aval}\n"
            f"Temporadas: {self.numero_temporadas}\n"
            f"Episódios: {self.numero_episodios}\n"
        )


#Chamando as classes para teste

#Criando os parametros para filmes, livros e séries

filmes_parametros = [
 {
     "titulo": "Como Se Fosse a Primeira Vez",
     "autor": "George Wing",
     "genero": "Comédia Romântica", 
     "ano_lancamento": 2004,  
     "classificacao_indicativa": "Livre",
     "diretor": "Peter Segal",
     "duracao_minutos": 99
     },

 {
     "titulo": "Coração Valente",
     "autor": "Mel Gibson,Randall Wallace",
     "genero": "Guerra/Ação/Drama", 
     "ano_lancamento": 1995, 
     "classificacao_indicativa": "18+",
     "duracao_minutos": 178, 
     "diretor": "Mel Gibson"
 },

 {
     "titulo": "Como Treinar o Seu Dragão 1",
     "autor": "Cris Sanders,Dean DeBlois",
     "genero": "Infantil/Animação/Aventura/Fantasia", 
     "ano_lancamento": 2010 , 
     "classificacao_indicativa": "10+",
     "duracao_minutos": 98, 
     "diretor": "Chris Sanders,Dean DeBlois"
     }
]


livros_parametros = [
    {
     "titulo": "Hamlet", 
     "autor": "William Shakespeare",
     "genero": "Tragedia",
     "ano_lancamento": 1600, 
     "numeros_paginas":320 ,
     "editora": "Penguin Classics",
     "isbn": "8595080737"
     
     },

    {
        "titulo": "Harry Potter e o Prisioneiro de Azkaban", 
        "autor": "J.K. Rowling",
        "genero": "Fantasia",
        "ano_lancamento": 1999,
        "editora": "Bloomsbury",
        "isbn": "1234567890", 
        "numeros_paginas": 317
        
    },

    {
        "titulo": "Ikigai", 
        "autor": "Héctor García, Francesc Miralles",
        "genero": "Autoajuda",
        "ano_lancamento": 2016, 
        "editora": "Editora Sextante",
        "isbn": "9788575424179",
        "numeros_paginas": 160
        
    }
]


series_parametros = [
    {
    "titulo": "Stranger Things",
     "autor": "Duffer Brothers", 
     "diretor": "The Duffer Brothers",
     "genero": "Suspense/Terror", 
     "ano_lancamento": 2016, 
     "numero_temporadas": 5, 
     "numero_episodios": 42, 
     "status": "Em produção"
     },

    {
    "titulo": "Blindspost",
     "autor": "Martin Gero",
     "diretor": "Michael M. Robin", 
     "genero": "Thriller/Mistério/Policial", 
     "ano_lancamento": 2015, 
     "numero_temporadas": 5, 
     "numero_episodios": 100, 
     "status": "Finalizada"
     },

    {
    "titulo": "La Casa de Papel",
     "autor": "Alex Pina", 
     "diretor": "Jesús Colmenar",
     "genero": "Suspense/Terror", 
     "ano_lancamento": 2016, 
     "numero_temporadas": 5, 
     "numero_episodios": 42, 
     "status": "Finalizada"
     }
    
]

#Criando lista de notas  de avaliação para os filmes, livros e séries

filmes_notas_avaliacao = [6.8,8.4,9.0]
livros_notas_avaliacao = [9.5,8.7,7.9]
series_notas_avaliacao = [8.6,8.2,7.3]


#Criando o metodo de avaliação para os filmes, livros e séries

filmes = [Filme(**informacao_filme) for informacao_filme in filmes_parametros]
livros = [Livro(**informacao_livro) for informacao_livro in livros_parametros]
series = [Serie(**informacao_serie) for informacao_serie in series_parametros]

#Avaliando os filmes, livros e séries

for filme,nota in zip(filmes,filmes_notas_avaliacao):
    filme.avaliar(nota)

for livro,nota in zip(livros,livros_notas_avaliacao):
    livro.avaliar(nota)

for serie,nota in zip(series,series_notas_avaliacao):
    serie.avaliar(nota)


#Criando o metodo de descrição para os filmes, livros e séries

print("DESCRIÇÕES DOS FILMES".center(150))
print()

for filme in filmes:
    filme.descricao()
print("-" * 160)  # Adiciona uma linha separadora entre as seções  

  
print("DESCRIÇÕES DOS LIVROS".center(150))
print()

for livro in livros:
    livro.descricao()
    print()  # Adiciona uma linha em branco entre as descrições dos livros
print("-" * 160)  # Adiciona uma linha separadora entre as seções


print("DESCRIÇÕES DAS SÉRIES".center(150))
print()

for serie in series:
    serie.descricao()
    print()  # Adiciona uma linha em branco entre as descrições das séries
print("-" * 160)  # Adiciona uma linha separadora entre as seções
           













        


      

