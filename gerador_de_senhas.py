# ================================
# GERADOR DE SENHAS ALEATÓRIAS
# ================================

# Importa o módulo random
# Ele será usado para escolher caracteres aleatórios
import random

# Importa o módulo string
# Ele possui conjuntos prontos de letras, números e símbolos
import string


# ==========================================
# DEFININDO OS CARACTERES DISPONÍVEIS
# ==========================================

# Letras minúsculas: abcdef...
letras_minusculas = string.ascii_lowercase

# Letras maiúsculas: ABCDEF...
letras_maiusculas = string.ascii_uppercase

# Números: 0123456789
numeros = string.digits

# Caracteres especiais: !@#$%...
caracteres_especiais = string.punctuation


# ==========================================
# JUNTANDO TODOS OS CARACTERES
# ==========================================

# Aqui estamos unindo tudo em uma única variável
# Assim a senha poderá usar qualquer tipo de caractere
todos_caracteres = (
    letras_minusculas +
    letras_maiusculas +
    numeros +
    caracteres_especiais
)


# ==========================================
# PEDINDO O TAMANHO DA SENHA
# ==========================================

# input() recebe o valor digitado pelo usuário
# int() converte o texto para número inteiro
tamanho = int(input("Digite o tamanho da senha: "))


# ==========================================
# GERANDO A SENHA
# ==========================================

# Variável vazia para armazenar a senha
senha = ""

# O for vai repetir a quantidade de vezes
# definida pelo usuário
for i in range(tamanho):

    # random.choice() escolhe UM caractere aleatório
    caractere = random.choice(todos_caracteres)

    # Adiciona o caractere na senha
    senha += caractere


# ==========================================
# MOSTRANDO O RESULTADO
# ==========================================

print("\nSenha gerada:")
print(senha)