# Gera en/index.html a partir de index.html (versão portuguesa), e põe o seletor PT/EN nas duas.
# Uso, na raiz do repositório: python3 ferramentas/gerar-en.py .
import re, sys

RAIZ = sys.argv[1] if len(sys.argv) > 1 else "."
pt = open(f"{RAIZ}/index.html", encoding="utf-8").read()

# Seletor de língua (fora do .nav, para não interferir com o menu)
SELETOR_CSS = """
  .lingua { display: flex; gap: 2px; padding: 3px; border: 1px solid rgba(255,255,255,.18); border-radius: 999px; flex: none; }
  .lingua a { padding: 6px 10px; border-radius: 999px; font-size: 12px; font-weight: 700; letter-spacing: .06em; color: rgba(255,255,255,.65); text-decoration: none; transition: background .3s, color .3s; }
  .lingua a:hover { color: #fff; background: rgba(255,255,255,.08); }
  .lingua a.atual { color: #fff; background: rgba(255,255,255,.14); }
  .cabecalho .contentor > .direita { display: flex; align-items: center; gap: 12px; }
  @media (max-width: 600px) { .lingua a { padding: 5px 8px; font-size: 11px; } .cabecalho .contentor > .direita { gap: 6px; } }
"""
if ".lingua {" not in pt:
    pt = pt.replace("</style>", SELETOR_CSS + "</style>", 1)
    pt = re.sub(r'(    <nav class="nav" aria-label="Navegação principal">.*?</nav>)',
                lambda m: '    <div class="direita">\n' + m.group(1).replace("\n", "\n  ") +
                '\n      <div class="lingua" aria-label="Idioma"><a class="atual" href="./" hreflang="pt" lang="pt">PT</a><a href="en/" hreflang="en" lang="en">EN</a></div>\n    </div>',
                pt, count=1, flags=re.S)
    pt = pt.replace('<meta property="og:locale" content="pt_PT">',
                    '<meta property="og:locale" content="pt_PT">\n<link rel="alternate" hreflang="en" href="https://miguelcorreia97.github.io/portfolio/en/">', 1)
    open(f"{RAIZ}/index.html", "w", encoding="utf-8").write(pt)

T = [
 # cabeçalho e meta
 ("Miguel Correia · Designer gráfico de desporto", "Miguel Correia · Sports Graphic Designer"),
 ("Design gráfico para clubes de futebol, marcas e instituições: identidades visuais, publicações de jogo e vídeo. Porto.",
  "Graphic design for football clubs, brands and institutions: visual identities, matchday posts and video. Porto, Portugal."),
 ("Miguel Correia, designer gráfico de desporto, com exemplos de publicações para o Salgueiros e o CIC",
  "Miguel Correia, sports graphic designer, with sample posts for Salgueiros and CIC"),
 ("Design ✦ Branding ✦ Futebol ✦ Identidade ✦", "Design ✦ Branding ✦ Football ✦ Identity ✦"),
 ('aria-label="Navegação principal"', 'aria-label="Main navigation"'),
 ('aria-label="Idioma"><a class="atual" href="./" hreflang="pt" lang="pt">PT</a><a href="en/" hreflang="en" lang="en">EN</a>',
  'aria-label="Language"><a href="../" hreflang="pt" lang="pt">PT</a><a class="atual" href="./" hreflang="en" lang="en">EN</a>'),
 ('<link rel="alternate" hreflang="en" href="https://miguelcorreia97.github.io/portfolio/en/">',
  '<link rel="alternate" hreflang="pt" href="https://miguelcorreia97.github.io/portfolio/">'),
 ('content="pt_PT"', 'content="en_GB"'),
 ('content="https://miguelcorreia97.github.io/portfolio/"', 'content="https://miguelcorreia97.github.io/portfolio/en/"'),
 ('<html lang="pt-PT">', '<html lang="en">'),
 # abertura
 ("Estudante de Gestão na Católica Porto Business School. Crio a comunicação visual de clubes, marcas e instituições: cartazes de jogo, redes sociais e identidades visuais.",
  "Management student at Católica Porto Business School. I create visual communication for clubs, brands and institutions: matchday posters, social media and visual identities."),
 ("Olá! Sou o Miguel Correia, designer gráfico", "Hi! I'm Miguel Correia, a graphic designer"),
 ("A minha experiência", "My experience"),
 # experiência
 ("Setembro 2025–presente", "September 2025–present"),
 ("Cartazes e publicações para cursos de IA, saúde digital e formação técnica.", "Posters and posts for courses on AI, digital health and technical training."),
 ("Designer e gestor de projetos · Marketing", "Designer &amp; project manager · Marketing"),
 ("Outubro 2025–presente", "October 2025–present"),
 ("Manual de identidade, vídeos, destaques e conteúdo para as redes do clube.", "Brand manual, videos, highlight covers and social media content for the club."),
 ("Sistema visual completo para a comunicação digital do clube.", "Complete visual system for the club's digital communication."),
 ("Treinador adjunto · Sub-9", "Assistant coach · U-9"),
 ("Maio–setembro 2025", "May–September 2025"),
 ("Preparação e condução de treinos e jogos, e comunicação com pais e equipa técnica.", "Planning and running training sessions and matches, and communicating with parents and coaching staff."),
 ("Atleta federado · futebol", "Federated football player"),
 ("Atleta federado · ginástica artística", "Federated artistic gymnast"),
 ("Competições a nível nacional.", "National-level competitions."),
 ("Licenciatura em Gestão", "Bachelor's in Management"),
 ("Ensino secundário em Economia", "High school, Economics"),
 # trabalhos
 ("O meu trabalho", "My work"),
 ('aria-label="Filtrar trabalhos por tema"', 'aria-label="Filter work by theme"'),
 ("Proposta de identidade visual · 2026", "Visual identity proposal · 2026"),
 ("Proposta de identidade visual", "Visual identity proposal"),
 ("Um sistema visual para as redes sociais do clube, do manual de marca às publicações de cada jornada.",
  "A visual system for the club's social media, from the brand manual to every matchday post."),
 ("Marketing · 2026–presente", "Marketing · 2026–present"),
 ("Manual de identidade, capas de destaques e vídeos de abertura e fecho para o clube de investimento da Católica Porto.",
  "Brand manual, highlight covers, and intro and outro videos for Católica Porto's investment club."),
 ("Design gráfico · 2025–presente", "Graphic design · 2025–present"),
 ("Cartazes e publicações para cursos de inteligência artificial, saúde digital e formação técnica, incluindo parcerias com as associações de estudantes da FEUP e do ISEP.",
  "Posters and posts for courses on artificial intelligence, digital health and technical training, including partnerships with the FEUP and ISEP student associations."),
 ("8 imagens", "8 images"), ("6 imagens", "6 images"),
 # alt / aria / títulos
 ("Capa da proposta de identidade visual do Salgueiros SC", "Cover of the Salgueiros SC visual identity proposal"),
 ("Cartaz de dia de jogo Salgueiros vs. Alpendorada", "Matchday poster, Salgueiros vs. Alpendorada"),
 ("Publicação com o onze inicial do Salgueiros", "Salgueiros starting XI post"),
 ("Publicação de golo de Caio Ribas aos 75 minutos", "Goal post for Caio Ribas in the 75th minute"),
 ("Publicação com o resultado final Salgueiros 2-0 Alpendorada", "Full-time result post, Salgueiros 2-0 Alpendorada"),
 ("Calendário dos jogos de abril do Salgueiros", "Salgueiros April fixtures"),
 ("Publicação de boas-vindas ao jogador Scottini", "Welcome post for new signing Scottini"),
 ("Capa de comunicado oficial do Salgueiros", "Salgueiros official statement cover"),
 ("Capa do manual de identidade visual do CIC", "Cover of the CIC brand identity manual"),
 ("Capas dos destaques do Instagram do CIC", "CIC Instagram highlight covers"),
 ("Publicação de última chamada para o curso de Chatbots em Saúde", "Last-call post for the Chatbots in Healthcare course"),
 ("Anúncio do curso de GenAI para enfermeiros", "Announcement of the GenAI for Nurses course"),
 ("Cartaz de formação técnica em parceria com a AEFEUP", "Technical training poster in partnership with AEFEUP"),
 ("Cartaz de formação técnica em parceria com a AEISEP", "Technical training poster in partnership with AEISEP"),
 ("Ver projeto: Proposta de identidade visual do Salgueiros", "View project: Salgueiros visual identity proposal"),
 ("Ver projeto: Identidade visual do CIC", "View project: CIC visual identity"),
 ("Ver vídeo: ", "Watch video: "),
 ('aria-label="Pastas do projeto"', 'aria-label="Project folders"'),
 ("CIC Talks · Introdução", "CIC Talks · Intro"), ("CIC Talks · Encerramento", "CIC Talks · Outro"),
 ("Make It Make Cents · Introdução", "Make It Make Cents · Intro"), ("CIC · Introdução", "CIC · Intro"),
 ("Vídeo de abertura com o emblema do Salgueiros", "Intro video with the Salgueiros crest"),
 ("Vídeo de abertura do podcast CIC Talks", "Intro video for the CIC Talks podcast"),
 ("Vídeo de fecho do podcast CIC Talks", "Outro video for the CIC Talks podcast"),
 ("Vídeo vertical de abertura da série Make It Make Cents", "Vertical intro video for the Make It Make Cents series"),
 ("Vídeo de abertura do CIC", "CIC intro video"),
 ("Identidade visual do Salgueiros", "Salgueiros visual identity"),
 ("Identidade visual do CIC", "CIC visual identity"),
 ("Ampliar: ", "Enlarge: "),
 ("Dia de jogo", "Matchday"), ("Onze inicial", "Starting XI"), ("Resultado final", "Full-time result"),
 ("Calendário", "Fixtures"), ("Contratação", "New signing"), ("Comunicado oficial", "Official statement"),
 ("Destaques do Instagram", "Instagram highlights"), ("Chatbots em Saúde", "Chatbots in Healthcare"),
 ("GenAI para enfermeiros", "GenAI for Nurses"), ("Formação técnica · AEFEUP", "Technical training · AEFEUP"),
 ("Formação técnica · AEISEP", "Technical training · AEISEP"),
 ('aria-label="Fechar"', 'aria-label="Close"'), ('aria-label="Trabalho anterior"', 'aria-label="Previous work"'),
 ('aria-label="Trabalho seguinte"', 'aria-label="Next work"'),
 # descrições do lightbox
 ("Proposta de identidade visual para a comunicação digital do Salgueiros SC na época 2026/27. Um sistema flexível, com a chama como textura, vermelho e amarelo mostarda e títulos em Bebas Neue, que funciona com fotografia, recorte de jogador ou só fundo gráfico. Aqui ficam 8 dos 11 diapositivos.",
  "Visual identity proposal for Salgueiros SC's digital communication in the 2026/27 season. A flexible system, with the flame as a texture, red and mustard yellow, and headlines in Bebas Neue, that works with photography, player cut-outs or a graphic background alone. Here are 8 of the 11 slides."),
 ("Animação de abertura com o emblema do Sport Comércio e Salgueiros, que ganha forma em néon vermelho até revelar o lema «Na Alma do Nosso Povo».",
  "Intro animation with the Sport Comércio e Salgueiros crest, which takes shape in red neon until it reveals the motto «Na Alma do Nosso Povo» (In the Soul of Our People)."),
 ("Anúncio do Salgueiros vs. Alpendorada, com recorte do jogador sobre o fundo de chamas e data, hora e local num rodapé discreto. Faz parte da proposta de identidade visual para o clube.",
  "Announcement of Salgueiros vs. Alpendorada, with a player cut-out over the flame background and the date, time and venue in a discreet footer. Part of the visual identity proposal for the club."),
 ("A equipa titular e os suplentes alinhados à direita, com o capitão assinalado e uma fotografia de jogador a ocupar o lado esquerdo.",
  "The starting line-up and substitutes aligned on the right, with the captain marked and a player photo filling the left side."),
 ("Publicação para o momento do golo: o marcador, o minuto e o resultado atualizado, pensada para sair poucos segundos depois do lance.",
  "A post for the moment of the goal: the scorer, the minute and the updated score, designed to go out seconds after the play."),
 ("Fotografia do jogo com o título em grande e o resultado numa barra com os emblemas dos dois clubes.",
  "Match photo with a large headline and the score in a bar with both clubs' crests."),
 ("Os jogos do mês sobre a fotografia de equipa, com local, dia, adversário e hora de cada jogo.",
  "The month's fixtures over the team photo, with the venue, day, opponent and kick-off time of each match."),
 ("Apresentação de um reforço, com o nome em grande sobre o jogador e a mensagem de boas-vindas.",
  "Unveiling a new signing, with the name in large type over the player and a welcome message."),
 ("Peça só com fundo gráfico, para comunicados em que não há fotografia: emblema, título e a hashtag do clube.",
  "A graphic-only piece for statements without a photo: crest, headline and the club hashtag."),
 ("Manual de marca e comunicação do Católica Porto Investment Club, pensado para a equipa de marketing: logótipo, cores, tipografia e regras de aplicação. Aqui ficam 6 dos 15 diapositivos.",
  "Brand and communication manual for the Católica Porto Investment Club, made for the marketing team: logo, colours, typography and usage rules. Here are 6 of the 15 slides."),
 ("Animação de abertura com o emblema do CIC em dourado, que termina na assinatura «Your future. Your choice».",
  "Intro animation with the CIC crest in gold, ending on the tagline «Your future. Your choice»."),
 ("Animação de abertura do CIC Talks, o podcast do Católica Porto Investment Club: uma onda sonora em dourado abre o emblema circular com o microfone.",
  "Intro animation for CIC Talks, the Católica Porto Investment Club podcast: a gold sound wave opens up into the round badge with the microphone."),
 ("Fecho dos episódios do CIC Talks: o emblema volta a aparecer e desfaz-se numa onda sonora, a fazer par com a abertura.",
  "Outro for CIC Talks episodes: the badge comes back and dissolves into a sound wave, mirroring the intro."),
 ("Abertura em formato vertical da série de educação financeira «Make It Make Cents»: uma moeda dourada roda e apresenta o episódio 2, «What is dividend yield?».",
  "Vertical intro for «Make It Make Cents», a financial education series: a spinning gold coin introduces episode 2, «What is dividend yield?»."),
 ("Doze capas para os destaques do Instagram do CIC, com ícones dourados para eventos, recrutamento, podcast, workshops, departamentos e cada época do clube.",
  "Twelve covers for CIC's Instagram highlights, with gold icons for events, recruitment, podcast, workshops, departments and each club season."),
 ("Publicação de última chamada para um curso online, com as datas, o formato e o certificado destacados numa barra própria.",
  "Last-call post for an online course, with the dates, format and certificate highlighted in their own bar."),
 ("Anúncio de abertura de inscrições para um curso de inteligência artificial dirigido a profissionais de saúde.",
  "Announcement of enrolment for an artificial intelligence course aimed at healthcare professionals."),
 ("Cartaz A4 da formação técnica em parceria com a associação de estudantes da FEUP, com a tabela de cursos, horários e preços.",
  "A4 poster for technical training in partnership with the FEUP student association, with the table of courses, times and prices."),
 ("O mesmo cartaz adaptado à parceria com a associação de estudantes do ISEP, com outra cor e outros cursos.",
  "The same poster adapted for the partnership with the ISEP student association, with a different colour and courses."),
 # sobre mim
 ("Sou estudante do 3.º ano da licenciatura em Gestão na Católica Porto Business School e designer gráfico. Crio identidades visuais, conteúdos para redes sociais e vídeo, com foco na comunicação de clubes desportivos.",
  "I'm a third-year Management student at Católica Porto Business School and a graphic designer. I create visual identities, social media content and video, with a focus on communication for sports clubs."),
 ("Desde setembro de 2025 sou designer na Ciência e Letras, onde crio cartazes e publicações para os cursos de formação. Desde outubro de 2025 integro o departamento de Marketing do Católica Porto Investment Club como designer e gestor de projetos.",
  "Since September 2025 I've been a designer at Ciência e Letras, where I create posters and posts for its training courses. Since October 2025 I've been part of the Marketing department of the Católica Porto Investment Club as a designer and project manager."),
 ("Pratiquei ginástica artística no Sport Club do Porto e futebol no Geração Benfica e no Sport Clube Senhora da Hora, onde também fui treinador adjunto dos Sub-9. Em outubro de 2026 participei no LPBS Challenge, da Liga Portugal Business School.",
  "I did artistic gymnastics at Sport Club do Porto and played football at Geração Benfica and Sport Clube Senhora da Hora, where I was also assistant coach of the U-9 team. In October 2026 I took part in the LPBS Challenge, run by the Liga Portugal Business School."),
 ("Tenho formação em Gestão de Redes Sociais no Desporto e em Teoria de Design Gráfico (2026), e em Excel Avançado (2025). Falo português, inglês (B2) e espanhol (nível básico).",
  "I have training in Social Media Management in Sports and Graphic Design Theory (2026), and in Advanced Excel (2025). I speak Portuguese, English (B2) and basic Spanish."),
 ("anos de ginástica artística federada no Sport Club do Porto", "years of federated artistic gymnastics at Sport Club do Porto"),
 ("épocas de futebol federado no Geração Benfica e no Sport Clube Senhora da Hora", "seasons of federated football at Geração Benfica and Sport Clube Senhora da Hora"),
 ("fui treinador adjunto no Senhora da Hora em 2025", "former assistant coach at Senhora da Hora (2025)"),
 # acessibilidade e CV
 ("Saltar para o conteúdo", "Skip to content"),
 ("Descarregar CV", "Download CV"),
 # contacto
 ("Vamos trabalhar juntos", "Let's work together"),
 ("Procuro colaborar com clubes, marcas e projetos ligados ao desporto. Envie-me um email com o que precisa.",
  "I'm looking to work with clubs, brands and sports-related projects. Send me an email with what you need."),
 # script
 ("`Ver imagem ${k + 1} de ${fotos.length}`", "`View image ${k + 1} of ${fotos.length}`"),
 (", imagem 1 de ${fotos.length}", ", image 1 of ${fotos.length}"),
]
en = pt
falhas = []
for a, b in sorted(T, key=lambda x: -len(x[0])):   # frases longas primeiro, para as curtas não as estragarem
    if a not in en: falhas.append(a); continue
    en = en.replace(a, b)

# palavras curtas: só em nós de texto / figcaption / botões
CURTAS = [("Portefólio", "Portfolio"), ("Experiência", "Experience"), ("Contacto", "Contact"), ("Designer gráfico", "Graphic designer"),
          ("Desporto", "Sport"), ("Formação", "Education"), ("Ferramentas", "Tools"), ("Futebol", "Football"), ("Todos", "All"), ("Institucional", "Institutional"),
          ("Sobre mim", "About me"), ("Golo", "Goal"), ("Futebol · Branding", "Football · Branding"), ("Futebol · Vídeo", "Football · Video"),
          ("CIC · Vídeo", "CIC · Video"), ("Vídeos", "Videos"), ("Vídeo", "Video"),
          ("Identidade", "Identity"), ("Publicações de jogo", "Matchday posts"), ("Identidade e Instagram", "Identity and Instagram")]
for a, b in sorted(CURTAS, key=lambda x: -len(x[0])):
    en, n = re.subn(r'(>\s*)' + re.escape(a) + r'(\s*<)', lambda m: m.group(1) + b + m.group(2), en)
    en, n2 = re.subn(r'(="|: )' + re.escape(a) + r'"', lambda m: m.group(1) + b + '"', en)
    if not (n or n2): falhas.append(a)

# caminhos relativos: a versão inglesa está numa subpasta
en = re.sub(r'(["\',(])(images|videos|fonts)/', r'\1../\2/', en)
# o CV em inglês
en = en.replace('href="cv/Miguel-Correia-CV.pdf"', 'href="../cv/Miguel-Correia-CV-EN.pdf"')

import os
os.makedirs(f"{RAIZ}/en", exist_ok=True)
open(f"{RAIZ}/en/index.html", "w", encoding="utf-8").write(en)
print("sem correspondência:", falhas)
