# Métodos de strings em Python


#1. Capitalize() => Converte o primeiro caractere em maiúscula

texto = "python é legal"
print(texto.capitalize())
# Saída: "Python é legal"

#2. Casefold() => Converte a string em minúscula

texto = "PYTHON É LEGAL"
print(texto.casefold())
# Saída: "python é legal"

#3. Center() => Retorna uma string centralizada

texto = "Python"
print(texto.center(10, "-"))
# Saída: "--Python--"

#4. Count() => Retorna o número de vezes que um valor especificado ocorre em uma string

texto = "banana"
print(texto.count("a"))
# Saída: 3

#5. Encode() => Retorna uma versão codificada da string

texto = "Python"
print(texto.encode())
# Saída: b'Python'

#6. Endswith() => Retorna verdadeiro se a string terminar com o valor especificado

texto = "arquivo.txt"
print(texto.endswith(".txt"))
# Saída: True

#7. Expandtabs() => Define o tamanho da tabulação da string

texto = "Python\tLegal"
print(texto.expandtabs(10))
# Saída: "Python    Legal"

#8. Find() => Procura na string um valor especificado e retorna a posição onde foi encontrado

texto = "Python"
print(texto.find("t"))
# Saída: 2

#9. Format() => Formata valores especificados em uma string

nome = "Ana"
idade = 20
print("Nome: {}, Idade: {}".format(nome, idade))

#10. Format_map() => Formata valores especificados em uma string

dados = {"nome": "Ana", "idade": 20}
print("Nome: {nome}, Idade: {idade}".format_map(dados))

#11. Index() => Procura na string um valor especificado e retorna a posição onde foi encontrado(Dá erro se o valor não for encontrado)

texto = "Python"
print(texto.index("t"))
# Saída: 2

#12. Isalnum() => Retorna verdadeiro se todos os caracteres na string forem alfanuméricos


texto = "Python123"
print(texto.isalnum())
# True

#13. Isalpha() => Retorna verdadeiro se todos os caracteres na string forem do alfabeto

texto = "Python"
print(texto.isalpha())
# True

#14. Isascii() => Retorna verdadeiro se todos os caracteres na string forem caracteres ASCII

texto = "Python"
print(texto.isascii())
# True

#15. Isdecimal() => Retorna verdadeiro se todos os caracteres na string forem decimais/isdecimal C isdigit C Isdigit C isnumeric 

texto = "123"
print(texto.isdecimal())
# True

#16. Isdigit() => Retorna verdadeiro se todos os caracteres na string forem dígitos

texto = "123"
print(texto.isdigit())
# True

#17. Isidentifier() => Retorna verdadeiro se a string for um identificador

texto = "variavel_1"
print(texto.isidentifier())
# True

##18. Islower() => Retorna verdadeiro se todos os caracteres na string forem minúsculos

texto = "python"
print(texto.islower())
# True

#19. Isnumeric() => Retorna verdadeiro se todos os caracteres na string forem numéricos

texto = "123"
print(texto.isnumeric())
# True

#20. Isprintable() => Retorna verdadeiro se todos os caracteres na string forem imprimíveis

texto = "Python\n"
print(texto.isprintable())
# False

#21. Isspace() => Retorna verdadeiro se todos os caracteres na string forem espaços em branco

texto = "   "
print(texto.isspace())
# True

#22. Istitle() => Retorna verdadeiro se a string seguir as regras de um título

texto = "Python É Legal"
print(texto.istitle())
# True

#23. Isupper() => Retorna verdadeiro se todos os caracteres na string forem maiúsculos

texto = "PYTHON"
print(texto.isupper())
# True

#24. Join() => Junta os elementos de um iterável ao final da string

lista = ["Python", "é", "legal"]
print(" ".join(lista))
# Saída: Python é legal

#25. Ljust() => Retorna uma versão justificada à esquerda da string

texto = "Python"
print(texto.ljust(10, "-"))
# Saída: Python----

#26. Lower() => Converte uma string para minúsculas

texto = "PYTHON"
print(texto.lower())
# Saída: python

#27. Lstrip() => Retorna uma versão com espaços à esquerda removidos da string

texto = "   Python"
print(texto.lstrip())
# Saída: Python

#28. Maketrans() => Retorna uma tabela de tradução a ser usada em traduções

tabela = str.maketrans("aeiou", "12345")
print(tabela)
# Saída: {97: 49, 101: 50, 105: 51, 111: 52, 117: 53}

#29. Partition() => Retorna uma tupla onde a string é dividida em três partes

texto = "Python-é-legal"
print(texto.partition("-"))
# Saída: ('Python', '-', 'é-legal')


#30. Replace() => Retorna a string onde um valor especificado é substituído por um valor especificado

texto = "Python é legal"
print(texto.replace("legal", "incrível"))
# Saída: Python é incrível

#31. Rfind() =>Procura na string um valor especificado e retorna a última posição onde foi encontrado

texto = "banana"
print(texto.rfind("a"))
# Saída: 5

#32. Rindex() =>	Procura na string um valor especificado e retorna a última posição onde foi encontrado(dá erro se o valor não for encontrado)

texto = "banana"
print(texto.rindex("a"))
# Saída: 5

#33. Rjust() => Retorna uma versão justificada à direita da string

texto = "Python"
print(texto.rjust(10, "-"))
# Saída: ----Python

#34. Rpartition() => Retorna uma tupla onde a string é dividida em três partes

texto = "Python-é-legal"
print(texto.rpartition("-"))
# Saída: ('Python-é', '-', 'legal')

#35. Rsplit() => Divide a string no separador especificado e retorna uma lista

texto = "a,b,c"
print(texto.rsplit(",", 1))
# Saída: ['a,b', 'c']

#36. Rstrip() => Retorna uma versão com espaços à direita removidos da string

texto = "Python   "
print(texto.rstrip())
# Saída: "Python"

#37. Split() => Divide a string no separador especificado e retorna uma lista

texto = "Python é legal"
print(texto.split())
# Saída: ['Python', 'é', 'legal']

#38. Splitlines() => Divide a string nas quebras de linha e retorna uma lista

texto = "Linha1\nLinha2"
print(texto.splitlines())
# Saída: ['Linha1', 'Linha2']

#39. Startswith() => Retorna verdadeiro se a string começar com o valor especificado

texto = "arquivo.txt"
print(texto.startswith("arquivo"))
# True

#40. Strip() => Retorna uma versão com espaços removidos da string

texto = "   Python   "
print(texto.strip())
# Saída: "Python"

#41. Swapcase() => Inverte os casos, minúsculas tornam-se maiúsculas e vice-versa

texto = "PyThOn"
print(texto.swapcase())
# Saída: pYtHoN

#42. Title() => Converte o primeiro caractere de cada palavra para maiúscula

texto = "python é legal"
print(texto.title())
# Saída: Python É Legal

#43. Translate() => Retorna uma string traduzida

tabela = str.maketrans("aeiou", "12345")
texto = "python é legal"
print(texto.translate(tabela))
# Saída: pyth4n 2 l2g1l

#44. Upper() => Converte uma string para maiúsculas

texto = "python"
print(texto.upper())
# Saída: PYTHON

#45. Zfill() => Preenche a string com um número especificado de valores 0 no início

texto = "42"
print(texto.zfill(5))
# Saída: 00042

# Zip() => Junta os elementos de dois ou mais iteráveis em tuplas

lista1 = ["a", "b", "c"]
lista2 = [1, 2, 3]
print(list(zip(lista1, lista2)))
# Saída: [('a', 1), ('b', 2), ('c', 3)]

