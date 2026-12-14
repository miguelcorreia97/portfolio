# VERSÃO ANTIGA (recuperada de uma conversa anterior). Serve de referência para o desenho do CV
# (CSS, lateral escura, estrutura das secções), mas o conteúdo está desatualizado:
# diz "2.º ano", o CIC aparece desde mar. 2026 em vez de out. 2025, não tem as versões em inglês
# e as cores são o roxo antigo, não o violeta #7F3AED e lima #C6FF34 do site.
# Os PDFs atuais estão em cv/ (Miguel-Correia-CV.pdf e Miguel-Correia-CV-EN.pdf).
# Precisa, na mesma pasta do HTML gerado, da pasta fonts/ (está na raiz do repositório) e de foto.jpg.
# Gera os dois CVs (HTML -> PDF A4) no formato com lateral escura.
from playwright.sync_api import sync_playwright

PORTEFOLIO = "miguelcorreia97.github.io/portfolio"

CSS = """
@font-face{font-family:Anton;src:url(fonts/anton-latin-400-normal.woff2)}
@font-face{font-family:Montserrat;font-weight:400;src:url(fonts/montserrat-latin-400-normal.woff2)}
@font-face{font-family:Montserrat;font-weight:500;src:url(fonts/montserrat-latin-500-normal.woff2)}
@font-face{font-family:Montserrat;font-weight:600;src:url(fonts/montserrat-latin-600-normal.woff2)}
@font-face{font-family:Montserrat;font-weight:700;src:url(fonts/montserrat-latin-700-normal.woff2)}
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:210mm;height:297mm}
body{font-family:Montserrat,sans-serif;font-size:8.4pt;line-height:1.42;color:#1A1622;display:grid;grid-template-columns:66mm 1fr;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.lado{background:#0B0712;color:#fff;padding:11mm 7mm 8mm 8.5mm;position:relative;overflow:hidden}
.lado::before{content:"";position:absolute;width:120mm;height:120mm;right:-70mm;top:-60mm;border-radius:50%;background:radial-gradient(circle,rgba(139,61,255,.55),transparent 62%)}
.lado::after{content:"";position:absolute;width:110mm;height:110mm;left:-60mm;bottom:-55mm;border-radius:50%;background:radial-gradient(circle,rgba(110,43,224,.35),transparent 62%)}
.lado > *{position:relative;z-index:1}
.foto{width:34mm;height:34mm;border-radius:50%;margin:0 0 6mm;background:linear-gradient(135deg,#8B3DFF,#6E2BE0);overflow:hidden;box-shadow:0 0 0 1.2mm rgba(139,61,255,.35)}
.foto img{width:100%;height:100%;object-fit:cover;display:block}
.lado h2{font-family:Anton;font-weight:400;text-transform:uppercase;font-size:11.5pt;letter-spacing:.04em;color:#fff;margin:5mm 0 2.2mm;padding-bottom:1.3mm;border-bottom:.5mm solid #8B3DFF}
.lado h2:first-of-type{margin-top:0}
.contacto p{margin-bottom:1.5mm;font-size:7.8pt;line-height:1.35;color:rgba(255,255,255,.85);word-break:break-word}
.contacto b{display:block;font-size:6.8pt;font-weight:600;color:#C9A7FF;letter-spacing:.03em}
.lista{list-style:none}
.lista li{margin-bottom:1.3mm;font-size:7.8pt;line-height:1.35;color:rgba(255,255,255,.85)}
.lista li small{display:block;color:#C9A7FF;font-size:7pt;font-weight:600}
.chips{display:flex;flex-wrap:wrap;gap:1.1mm}
.chips span{padding:.5mm 2mm;border-radius:10mm;background:rgba(139,61,255,.22);border:.25mm solid rgba(201,167,255,.45);font-size:7.1pt;font-weight:600;color:#fff}
.nivel{display:flex;justify-content:space-between;margin-bottom:1mm;font-size:7.8pt;color:rgba(255,255,255,.85)}
.nivel span:last-child{color:#C9A7FF;font-weight:600}
.principal{padding:11mm 11mm 8mm 10mm}
h1{font-family:Anton;font-weight:400;text-transform:uppercase;font-size:36pt;line-height:1.02;letter-spacing:.005em;color:#0B0712;padding-top:.05em}
.funcao{display:inline-block;margin-top:2.6mm;padding:1.1mm 3.4mm;background:linear-gradient(90deg,#6E2BE0,#8B3DFF);color:#fff;font-weight:700;font-size:8.4pt;letter-spacing:.07em;text-transform:uppercase}
.perfil{margin-top:4.4mm;font-size:8.9pt;line-height:1.55;color:#3B3546}
.principal h2{font-family:Anton;font-weight:400;text-transform:uppercase;font-size:12.5pt;letter-spacing:.03em;color:#0B0712;margin:5mm 0 2.6mm;display:flex;align-items:center;gap:3mm}
.principal h2::after{content:"";flex:1;height:.45mm;background:#8B3DFF}
.item{margin-bottom:3mm;break-inside:avoid}
.topo{display:flex;justify-content:space-between;gap:4mm;align-items:baseline}
.topo b{font-size:9.4pt;font-weight:700;color:#0B0712}
.topo span{flex:none;font-size:7.6pt;font-weight:600;color:#6E2BE0}
.cargo{font-weight:600;color:#3B3546;margin-top:.3mm}
.item ul{margin:1.2mm 0 0 3.6mm;color:#3B3546}
.item li{margin-bottom:.6mm;padding-left:.6mm}
.item li::marker{color:#8B3DFF}
"""

def item(org, data, cargo, pontos=()):
    li = "".join(f"<li>{p}</li>" for p in pontos)
    return f'<div class="item"><div class="topo"><b>{org}</b><span>{data}</span></div><p class="cargo">{cargo}</p>{"<ul>"+li+"</ul>" if li else ""}</div>'

def pagina(v):
    lado = f"""
    <aside class="lado">
      <div class="foto"><img src="foto.jpg" alt=""></div>
      <h2>Contacto</h2>
      <div class="contacto">
        <p><b>EMAIL</b>miguel.matias.correia@gmail.com</p>
        <p><b>LOCALIZAÇÃO</b>Porto, Portugal</p>
        <p><b>PORTEFÓLIO</b>{PORTEFOLIO}</p>
        <p><b>LINKEDIN</b>linkedin.com/in/<br>miguel-matias-correia-348351323</p>
      </div>
      <h2>Competências</h2>
      <div class="chips">{''.join(f'<span>{c}</span>' for c in v['competencias'])}</div>
      <h2>Ferramentas</h2>
      <div class="chips">{''.join(f'<span>{c}</span>' for c in v['ferramentas'])}</div>
      <h2>Línguas</h2>
      <div class="nivel"><span>Português</span><span>Nativo</span></div>
      <div class="nivel"><span>Inglês</span><span>B2</span></div>
      <div class="nivel"><span>Espanhol</span><span>Básico</span></div>
      <h2>Certificações</h2>
      <ul class="lista">{''.join(f'<li>{n}<small>{a}</small></li>' for n,a in v['certificacoes'])}</ul>
    </aside>"""
    principal = f"""
    <main class="principal">
      <h1>Miguel<br>Correia</h1>
      <span class="funcao">{v['funcao']}</span>
      <p class="perfil">{v['perfil']}</p>
      {''.join(f'<h2>{t}</h2>' + ''.join(item(*i) for i in its) for t, its in v['seccoes'])}
    </main>"""
    return f'<!doctype html><html lang="pt-PT"><head><meta charset="utf-8"><title>CV Miguel Correia</title><style>{CSS}</style></head><body>{lado}{principal}</body></html>'

CERT_DESIGN = [("Formação de Gestão de Redes Sociais no Desporto","2026"),("Curso de Teoria de Design Gráfico para Iniciantes","2026"),("Microsoft Excel Avançado","2025")]
CERT_GESTAO = [("Formação de Gestão de Redes Sociais no Desporto","2026"),("Microsoft Excel Avançado","2025"),("Curso de Teoria de Design Gráfico para Iniciantes","2026")]

CEL = ("Ciência e Letras – Formação Especializada","Set. 2025 – presente","Designer gráfico",
       ["Cartazes e publicações para cursos de IA, saúde digital e formação técnica, incluindo parcerias com as associações de estudantes da FEUP e do ISEP."])
CIC_D = ("Católica Porto Investment Club","Mar. 2026 – presente","Designer e gestor de projetos · Departamento de Marketing",
       ["Manual de identidade visual e de comunicação para a equipa de marketing.",
        "Vídeos de abertura do clube e do podcast CIC Talks, e capas de destaques do Instagram."])
CIC_G = ("Católica Porto Investment Club","Mar. 2026 – presente","Gestor de projetos de marketing e designer",
       ["Gestão de projetos de comunicação do departamento de Marketing.",
        "Criação do manual de identidade visual do clube e dos conteúdos em vídeo do podcast CIC Talks."])
SALG = ("Salgueiros SC · proposta","2026","Proposta de identidade visual para a comunicação digital",
       ["Sistema visual para a época 2026/27, com modelos para dia de jogo, onze inicial, golo, resultado e contratações, e intro em vídeo."])
TREINADOR = ("Sport Clube Senhora da Hora","Mai. – Set. 2025","Treinador adjunto · Sub-9",
       ["Apoio na preparação e condução de treinos e jogos.",
        "Comunicação com pais e equipa técnica e contacto com a organização interna do clube."])
TREINADOR_D = ("Sport Clube Senhora da Hora","Mai. – Set. 2025","Treinador adjunto · Sub-9",
       ["Preparação e condução de treinos e jogos, e comunicação com pais e equipa técnica."])
FUTEBOL = ("Sport Clube Senhora da Hora · Geração Benfica","2018 – 2025","Atleta federado · futebol (7 épocas)",
       ["Senhora da Hora (2021–2025) e Geração Benfica (2018–2021)."])
GINASTICA = ("Sport Club do Porto","2010 – 2018","Atleta federado · ginástica artística", ["Competições a nível nacional."])
LIC = ("Licenciatura em Gestão","2024 – 2027","Católica Porto Business School · Universidade Católica Portuguesa")
LPBS = ("LPBS Challenge · Liga Portugal Business School","Out. 2026","Participante",
       ["Programa de inovação colaborativa com desafios reais do futebol profissional português, na Arena Liga Portugal."])
SEC = ("Ensino secundário · Economia","2021 – 2024","Colégio Luso-Francês")

VERSOES = {
 "design": dict(
   funcao="Designer gráfico · Comunicação desportiva",
   perfil="Estudante do 2.º ano de Gestão na Católica Porto Business School e designer gráfico. Crio identidades visuais, publicações para redes sociais e vídeos para marcas, instituições e clubes. Pratiquei ginástica artística e futebol a nível federado e quero trabalhar na comunicação de clubes desportivos.",
   competencias=["Identidade visual","Design para redes sociais","Design desportivo","Motion e vídeo","Comunicação digital","Gestão de projetos"],
   ferramentas=["Figma","Photoshop","Premiere Pro","After Effects","CapCut","Canva"],
   certificacoes=CERT_DESIGN,
   seccoes=[("Experiência em design",[CEL,CIC_D,SALG]),("Desporto",[TREINADOR_D,FUTEBOL,GINASTICA]),("Formação",[LIC,LPBS,SEC])]),
 "gestao": dict(
   funcao="Gestão desportiva",
   perfil="Estudante do 2.º ano de Gestão na Católica Porto Business School, com percurso no desporto desde a infância: ginástica artística e futebol a nível federado, treinador adjunto de Sub-9 e participante no LPBS Challenge da Liga Portugal. Tenho experiência em gestão de projetos de marketing e em comunicação visual, e quero aplicá-la na gestão de clubes e na formação de jovens atletas.",
   competencias=["Gestão de projetos","Marketing e comunicação","Redes sociais no desporto","Trabalho com equipas técnicas","Formação de jovens","Excel avançado"],
   ferramentas=["Excel","Figma","Photoshop","Premiere Pro","Canva"],
   certificacoes=CERT_GESTAO,
   seccoes=[("Experiência",[CIC_G,TREINADOR,CEL]),("Formação e programas",[LIC,LPBS,SEC]),("Percurso desportivo",[FUTEBOL,GINASTICA])]),
}

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for nome, v in VERSOES.items():
        html = f"/home/claude/cv/cv-{nome}.html"
        open(html, "w", encoding="utf-8").write(pagina(v))
        pg = b.new_page(); pg.goto("file://" + html); pg.wait_for_timeout(600)
        fim = pg.evaluate("Math.round(Math.max(...[...document.querySelectorAll('.principal > *, .lado > *')].map(e=>e.getBoundingClientRect().bottom))/3.7795)")
        print(nome, "conteúdo termina aos", fim, "mm (página 297)")
        pg.pdf(path=f"/home/claude/cv/Miguel-Correia-CV-{nome}.pdf", format="A4", print_background=True, margin={"top":"0","bottom":"0","left":"0","right":"0"})
        pg.close()
    b.close()
