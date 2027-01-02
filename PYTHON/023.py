# Mensagem padrão com campos que serão substituídos
mensagem = "Cadastro concluído: [Primeiro Nome]. E-mail de acesso: [E-mail padronizado]"

# Solicita o nome completo do colaborador
nome = input("Digite o nome completo do colaborador:")

# Solicita o email do colaborador
email = input("Digite o email do colaborador:")

# Remove espaços extras do início e do fim do nome
nome = nome.strip()

# Remove espaços extras do email e converte para letras minúsculas
email = email.strip().lower()

# Encontra a posição do primeiro espaço no nome
posicao_espaco = nome.find(" ")

# Extrai o primeiro nome e capitaliza a primeira letra
pri_nome = nome[:posicao_espaco].capitalize()

# Substitui os campos da mensagem pelo primeiro nome e email formatado
mensagem = mensagem.replace("[Primeiro Nome]", pri_nome)\
                   .replace("[E-mail padronizado]", email)

# Exibe a mensagem final personalizada
print(mensagem)