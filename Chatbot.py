import random

# Dicionário de intenções e exemplos
intencoes = {
    "recomendacao_filme": [
        "me recomenda um filme", "indica um filme", "quero assistir algo",
        "me dá uma sugestão de filme", "qual filme você me recomenda?", "um filme bom para ver"
    ],
    "escolher_genero": [
        "ação", "terror", "comédia", "romance", "ficção", "aventura"
    ]
}

# Função para identificar intenção
def identificar_intencao(mensagem):
    mensagem = mensagem.lower()
    for nome_intencao, exemplos in intencoes.items():
        for exemplo in exemplos:
            if exemplo in mensagem:
                return nome_intencao
    return "desconhecida"

# Funções principais do bot
def iniciar_bot():
    print("🤖 Olá! Sou a indicadora de filmes. O que você está procurando hoje?")

def finalizar_bot():
    print("👋 Aproveite o filme!")

def recomendar_filme():
    print("Bot: Claro! Qual gênero você prefere? (ação, comédia, romance, ficção, aventura, terror)")

def recomendar_por_genero(mensagem):
    generos = {
        "ação": ["Batman: O Cavaleiro das Trevas", "Mad Max: Estrada da Fúria", "Duro de Matar", "John Wick", "O Exterminador do Futuro 2"],
        "comédia": ["As Branquelas", "Um Espião e Meio", "Uma Família do Bagulho", "The Blackening", "Jumanji: Bem-Vindo à Selva"],
        "terror": ["A Entidade", "Midsommar: O Mal Não Espera a Noite", "Suspiria", "Hereditário", "A Morte do Demônio: A Ascensão"],
        "romance": ["Como Eu Era Antes de Você", "Uma Linda Mulher", "Ele Não Está Tão Afim de Você", "Como Perder um Homem em 10 Dias", "10 Coisas que Eu Odeio em Você"],
        "ficção": ["MIB: Homens de Preto", "Jason X", "Sharkboy e Lavagirl", "Zathura: Uma Aventura no Espaço", "Interestelar"],
        "aventura": ["O Impossível", "A Ilha da Fantasia", "Viagem 2: A Ilha Misteriosa", "Assim na Terra como no Inferno", "A 5ª Onda"]
    }

    for genero, filmes in generos.items():
        if genero in mensagem:
            filme_escolhido = random.choice(filmes)
            print(f"Bot: Que tal um filme de {genero}? Recomendo '{filme_escolhido}'. 🎥")
            return
    print("Bot: Não entendi o gênero 😅. Tente algo como 'ação', 'comédia' ou 'terror'.")

def main():
    iniciar_bot()
    aguardando_genero = False

    while True:
        mensagem = input("Você: ").lower()
        intencao = identificar_intencao(mensagem)

        if mensagem in ["sair", "tchau", "encerrar"]:
            finalizar_bot()
            break

        elif aguardando_genero:
            recomendar_por_genero(mensagem)
            aguardando_genero = False

        elif intencao == "recomendacao_filme":
            recomendar_filme()
            aguardando_genero = True

        elif intencao == "escolher_genero":
            recomendar_por_genero(mensagem)

        else:
            print("Bot: Desculpe, ainda estou aprendendo a responder isso.")

if __name__ == "__main__":
    main()
