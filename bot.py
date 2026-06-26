import random
import time
from playwright.sync_api import sync_playwright

NOMES = [
    "lucas", "gabriel", "mateus", "joao", "pedro", "tiago", "felipe", "bruno", "carlos", "eduardo", "rodrigo", "rafael", "andre", "vitor", "igor", "daniel",
    "ana", "maria", "julia", "beatriz", "mariana", "larissa", "fernanda", "leticia", "camila", "amanda", "bruna", "carolina", "jessica", "aline", "gabriela", "isabela",
    "francisco", "antonio", "jose", "manoel", "raimundo", "severino", "claudio", "marcelo",
    "francisca", "antonia", "lucia", "regina", "fatima", "tereza", "marcia", "adriana"
]

SOBRENOMES = [
    "silva", "santos", "oliveira", "souza", "rodrigues", "ferreira", "alves", "pereira", "lima", "gomes", "costa", "ribeiro", "martins", "carvalho",
    "melo", "medeiros", "almeida", "nascimento", "araujo", "bezerra", "dantas", "macedo", "cavalcanti", "lopes", "soares", "vieira", "machado",
    "teixeira", "mendes", "freitas", "barros", "tavares", "nunes", "pinheiro", "brito", "goncalves", "cardoso", "borges", "ramos"
]

PROVEDORES = ["gmail.com", "hotmail.com", "outlook.com", "yahoo.com.br", "uol.com.br"]

def gerar_email_ficticio():
    nome = random.choice(NOMES)
    sobrenome = random.choice(SOBRENOMES)
    numero = random.randint(10, 99)
    provedor = random.choice(PROVEDORES)
    return f"{nome}.{sobrenome}{numero}@{provedor}"

OPCOES_FORMULARIO = {
    "faixa_etaria": ["De 14 a 15 anos", "De 16 a 18 anos", "De 19 a 22 anos", "De 23 a 30 anos", "Mais de 30 anos"],
    "naturalidade": ["Natal/RN", "Parnamirim/RN", "Macaiba", "São José de Mipibu"],
    "genero": ["Masculino", "Feminino", "Outra identidade de gênero", "Prefiro não dizer"],
    "ja_doou": ["Sim", "Não"],
    "barreira": ["Veias finas/punção", "Critérios básicos", "Impedimentos temporário", "Condições de saúde", "Experiências negativas anteriores"],
    "frequencia": ["Nunca doei", "Já doei uma vez", "Já doei algumas vezes", "Doo regularmente"],
    "periodo": ["Não", "Sim, nos últimos 3 meses", "Sim, nos últimos 6 meses", "Sim, nos últimos 12 meses", "Sim, há mais de 12 meses"],
    "sentimento_medo": [
        "Medo de agulhas e da dor da picada.",
        "Medo de desmaiar, passar mal, sentir tontura ou fraqueza.",
        "Sensação de aflição, ansiedade ou nojo ao ver sangue.",
        "Medo de descobrir alguma doença durante os exames de triagem do sangue.",
        "Desconforto, aversão ou nervosismo ao estar em ambientes hospitalares/clínicos."
    ],
    "duvida": ["Quem poder doar (Idade, peso, saúde)", "Como funciona o processo de doação", "Segurança e riscos de doação", "Efeitos no sangue no sangue ou no corpo", "Não tenho dúvidas / já sei como funciona"],
    "medo_receio": ["Sim", "Não"],
    "impede_inseguro": ["Medo de agulha ou de sentir dor", "Medo de passar mal (Tontura, desmaio, fraqueza)", "Desconforto ao ver sangue", "Medo de descobrir alguma doença nos exames", "Desconforto em ambientes de hospital/clínica"],
    "dificuldade": [
        "Distância do Hemonorte da minha casa",
        "Falta de tempo no dia a dia devido à sobrecarga de trabalho ou estudos.",
        "Horário de funcionamento incompatível com minha rotina",
        "Dificuldade de locomoção ou de custos para ir",
        "Receio de pegar filas longas e perder muito tempo esperando o atendimento."
    ],
    "motivaria": [
        "Campanhas com unidades móveis (ônibus) indo até meu bairro, IFRN ou trabalho.",
        "Um aplicativo ou site fácil para agendar horário marcado e não pegar fila.",
        "Benefícios mais atrativos garantidos por lei (ex: folgas no trabalho, meia-entrada, isenção em concursos).",
        "Receber uma mensagem no celular avisando que \"Seu sangue salvou uma vida hoje\".",
        "Receber gratuitamente e de forma rápida um check-up detalhado dos meus exames de sangue."
    ]
}

def rodar_demonstracao(total_respostas):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=100) 
        page = browser.new_page()
        
        url = "https://docs.google.com/forms/d/e/1FAIpQLScQXLwS7vIovldNBYEmsTYzbEcJe4jewVDTTBAPa3rB_mK-EQ/viewform?usp=header"
        
        def responder_random(palavra_chave_pergunta, chave_opcoes):
            escolha = random.choice(OPCOES_FORMULARIO[chave_opcoes])
            card = page.locator("div[role='listitem']").filter(has_text=palavra_chave_pergunta)
            card.locator(f"div[data-value='{escolha}']").click()

        for i in range(1, total_respostas + 1):
            print(f"📊 [Progresso: {i}/{total_respostas}] Preenchendo formulário...")
            
            if i == 1:
                page.goto(url)
            
            email_ficticio = gerar_email_ficticio()
            card_email = page.locator("div[role='listitem']").filter(has_text="E-mail")
            card_email.locator("input[type='text'], input[type='email']").fill(email_ficticio)
            responder_random("faixa etária", "faixa_etaria")
            responder_random("naturalidade", "naturalidade")
            responder_random("gênero", "genero")
            responder_random("já doou sangue", "ja_doou")
            responder_random("barreira física", "barreira")
            responder_random("frequência você doa", "frequencia")
            responder_random("período abaixo", "periodo")
            responder_random("afasta você da decisão", "sentimento_medo")
            responder_random("principal dúvida", "duvida")
            responder_random("medo ou receio", "medo_receio")
            responder_random("deixa inseguro", "impede_inseguro") 
            responder_random("maior dificuldade", "dificuldade")
            responder_random("mais motivaria você", "motivaria")
            page.get_by_role("button", name="Enviar").click()
            
            if i < total_respostas:
                page.get_by_text("Enviar outra resposta", exact=False).click()
                
        print(f"\n🎉 Concluído com sucesso! O bot realizou {total_respostas} envios.")
        browser.close()

if __name__ == "__main__":
    quantidade_sorteada = random.randint(30, 45)
    print(f"🎲 Quantidade de formulários a preencher nesta rodada: {quantidade_sorteada}")
    rodar_demonstracao(quantidade_sorteada)