"""Textos das páginas institucionais (sobre, metodologia, contato, privacidade) e do resumo da página inicial.

Usado por gerar_paginas.py. Cada função devolve o HTML do <main> e lê os números reais dos dados do site; os trechos de
anúncios, medição de visitas e e-mail só aparecem quando estão configurados em site/config.js.
Tudo isto é HTML puro: o Google (e qualquer robô sem JavaScript) lê o texto completo.
"""
import html as _html

import guias as GU

ISSUE = "https://github.com/radarcampinas/radarcampinas/issues/new?template=erro-nos-dados.md"
SAPL = "https://sapl.campinas.sp.leg.br"
TCE = "https://transparencia.tce.sp.gov.br/municipio/campinas"
PNCP = "https://pncp.gov.br"
MARCAS = [
    ("Oficial", "Copiado do registro oficial da Câmara, sem alteração."),
    ("Calculado", "Conta feita por nós em cima de dados oficiais (por exemplo, quantas sessões a pessoa frequentou)."),
    ("Conferido", "Comparamos o número com outra fonte oficial e ele bateu."),
    ("Estimativa", "Uma regra ou programa nosso lê o texto (por exemplo, para decidir o grupo de uma proposta). Pode errar."),
    ("Não confirmado", "Não conseguimos conferir com uma segunda fonte. O dado pode estar certo, mas só temos a palavra do sistema de origem."),
]


def _e(s):
    return _html.escape(str(s if s is not None else ""), quote=True)


def _ul(itens, estilo="padding-left:20px;display:flex;flex-direction:column;gap:8px"):
    return f'<ul style="{estilo}">' + "".join(f"<li>{i}</li>" for i in itens) + "</ul>"


def _a(href, texto, externo=False):
    return f'<a href="{_e(href)}"' + (' target="_blank" rel="noopener"' if externo else "") + f">{texto}</a>"


# ---------------------------------------------------------------- página inicial (resumo no HTML)
def home_html(c):
    B, M, nf, dbr = c["BASE"], c["META"], c["nf"], c["dbr"]
    cards = [(nf(len(c["G"]["vereadores"])), "mandatos na 19ª legislatura"), (nf(M["total_sessoes_com_lista"]), "sessões com lista de presença"),
             (nf(M["total_votacoes_nominais"]), "votações com o voto de cada vereador"), (nf(c["GR"]["total_propostas"]), "propostas apresentadas"), (nf(c["LEIS"]["n"]), "leis sancionadas")]
    cartoes = '<div class="grade" style="margin:16px 0">' + "".join(
        f'<div class="card" style="flex:1 1 170px"><div class="grande-num" style="font-size:2.2rem;line-height:1.1">{n}</div><div style="font-weight:600;color:var(--ink)">{r}</div></div>' for n, r in cards) + "</div>"
    vs = "".join(f'<li><a href="{B}vereador/{c["slugs"][v["id"]]}/">{_e(v["nome"])}</a> <span class="suave">({_e(v.get("partido") or "sem partido")})</span></li>'
                 for v in sorted(c["G"]["vereadores"], key=lambda v: v["nome"]))
    explorar = _ul([
        _a(B + "vereadores/", "<b>Vereadores</b>") + ": presença nas sessões, votos e propostas de cada um.",
        _a(B + "leis/", "<b>O que virou lei</b>") + f": {nf(c['LEIS']['n'])} leis sancionadas desde {dbr(M['inicio'])} e quem apresentou cada projeto.",
        _a(B + "pedidos-repetidos/", "<b>Pedidos repetidos</b>") + ": quando o mesmo tipo de pedido volta várias vezes para a mesma rua.",
        _a(B + "bairros/", "<b>Bairros</b>") + ": o que os vereadores pediram para cada bairro.",
        _a(B + "gastos/", "<b>Gastos</b>") + ": quanto a Prefeitura e suas entidades pagaram, segundo o TCE-SP.",
        _a(B + "licitacoes/", "<b>Licitações e contratos</b>") + ": compras publicadas no PNCP.",
        _a(B + "metodologia/", "<b>Metodologia</b>") + ": de onde vêm os dados e como cada número é calculado.",
    ])
    return f"""<div class="pag">
<p class="eyebrow">Câmara Municipal de Campinas · 19ª legislatura</p>
<h1>O que cada vereador faz, com dados oficiais.</h1>
<p class="lede">Presença, votos e propostas desde {dbr(M['inicio'])}. Sem nota e sem opinião.</p>
<p>O Radar Campinas reúne os dados que a Câmara Municipal, o Tribunal de Contas do Estado (TCE-SP) e o Portal Nacional de Contratações Públicas (PNCP) já publicam e os organiza em linguagem simples:
quem esteve nas sessões, como cada vereador votou, o que propôs, quais projetos viraram lei, quanto a Prefeitura pagou e que compras e contratos ela abriu.
Cada número tem link para a fonte oficial, e uma marca diz se ele foi copiado do registro oficial, calculado por nós ou se é uma estimativa.</p>
{cartoes}
<h2>Guias: entenda antes de cobrar</h2>
{_ul([_a(B + "guias/" + s + "/", "<b>" + t + "</b>") + ". " + d for s, t, d, _ in GU.GUIAS])}
<h2>Os vereadores de Campinas</h2>
<ul style="columns:2 240px;column-gap:28px;list-style:none;padding:0;margin:0 0 8px">{vs}</ul>
<h2>Explore</h2>
{explorar}
<p class="suave">Este site é independente e <b>não oficial</b>: não tem ligação com a Câmara, a Prefeitura, partidos ou candidatos. Dados atualizados em {dbr(M['gerado_em'])}. O resumo acima é o conteúdo básico da página; os gráficos, a busca por rua e o salariômetro funcionam com JavaScript.</p>
</div>"""


def rodape_html(c):
    B, M, dbr = c["BASE"], c["META"], c["dbr"]
    return f"""<p class="ao-vivo"><b>Dados atualizados em {dbr(M['gerado_em'])}</b> · Câmara até a sessão de {dbr(M['ultima_sessao_com_lista'])}</p>
<p>Dados oficiais da Câmara Municipal de Campinas, do TCE-SP e do PNCP. Este site não dá nota, não compara vereadores e não opina: cada informação tem link para a fonte oficial.</p>
<p class="rodape-links"><a href="{B}privacidade/">Privacidade e termos</a> · <a href="{B}sobre/">Entenda o site</a> · <a href="{B}guias/">Guias</a> · <a href="{B}metodologia/">Metodologia</a> · <a href="{B}contato/">Contato</a> · <a href="{ISSUE}" target="_blank" rel="noopener">Reportar erro</a></p>"""


# ---------------------------------------------------------------- sobre
def sobre_html(c):
    B, M, nf, dbr = c["BASE"], c["META"], c["nf"], c["dbr"]
    passos = "".join(f"<li><b>{t}</b> {d}</li>" for t, d in [
        ("Buscamos os dados oficiais.", "Copiamos o que a Câmara Municipal, o Tribunal de Contas (TCE-SP) e o Portal Nacional de Contratações (PNCP) já publicam. Nada é inventado, e não usamos redes sociais nem notícias."),
        ("Organizamos em palavras simples.", "Juntamos presença, votos e propostas de cada vereador, separamos as propostas em grupos fáceis de entender (como pedidos de melhoria e homenagens) e cruzamos os pedidos de cada rua."),
        ("Mostramos de onde veio cada número.", "Em cada informação há uma marca que diz se ela é oficial, se foi calculada por nós ou se é uma estimativa. As propostas, votações e leis têm link para a página oficial."),
    ])
    grupos = ", ".join(_a(f"{B}grupo/{c['slug'](g['nome'])}/", _e(g["nome"].lower())) for g in M["grupos"])
    encontra = _ul([
        _a(B + "vereadores/", "<b>Vereadores</b>") + f": presença nas sessões, como votou e as propostas de cada um dos {len(c['G']['vereadores'])} mandatos.",
        _a(B + "leis/", "<b>O que virou lei</b>") + ": as leis sancionadas e quem apresentou cada projeto.",
        _a(B + "pedidos-repetidos/", "<b>Pedidos repetidos</b>") + ": quando o mesmo pedido volta várias vezes para a mesma rua.",
        _a(B + "bairros/", "<b>Pedidos por bairro</b>") + ": o que os vereadores pediram para cada bairro.",
        _a(B + "gastos/", "<b>Gastos</b>") + ": quanto a Prefeitura pagou e a quem.",
        _a(B + "licitacoes/", "<b>Licitações</b>") + ": compras e contratos da Prefeitura.",
        f"<b>Grupos de propostas</b>: {grupos}.",
    ])
    marcas = _ul([f"<b>{n}:</b> {d}" for n, d in MARCAS])
    return f"""<p class="eyebrow">Entenda o site</p>
<h1>O que é o Radar Campinas</h1>
<p style="font-size:1.15rem">Um jeito fácil de ver o que acontece na Câmara de Campinas e nas contas da cidade. Pegamos os dados que os próprios órgãos públicos publicam e organizamos para qualquer pessoa entender, sem precisar saber como funciona a política.</p>
<h2>Em 3 passos</h2>
<ol style="padding-left:22px;display:flex;flex-direction:column;gap:10px">{passos}</ol>
<h2>O que você encontra aqui</h2>
{encontra}
<h2>O que o site não faz</h2>
{_ul(["<b>Não dá nota nem opina.</b> Não dizemos quem é bom ou ruim. Mostramos os dados e você tira suas conclusões.",
      "<b>Não prova irregularidade.</b> Um pedido repetido, uma licitação ou um gasto alto não significam, sozinhos, que algo está errado.",
      "<b>Não é um site oficial.</b> É uma leitura dos dados públicos. Para o texto completo, use sempre o link para a fonte oficial."])}
<h2>Como ler as marcas</h2>
<p>Cada informação do site tem uma marca. O significado é este:</p>
{marcas}
<h2>Perguntas rápidas</h2>
<h3>Os dados estão atualizados?</h3>
<p>Os dados foram copiados em {dbr(M['gerado_em'])}, e a presença vai até a sessão de {dbr(M['ultima_sessao_com_lista'])}. A atualização roda todos os dias. Quando uma fonte não responde, o rodapé do site avisa o que ficou pendente.</p>
<h3>Posso confiar nos números?</h3>
<p>Comparamos o que calculamos com outras fontes oficiais sempre que existe uma (por exemplo, a presença com o relatório da Câmara). O que não deu para conferir fica marcado como “não confirmado”. A página {_a(B + "metodologia/", "Metodologia")} explica cada conta e mostra o resultado das conferências.</p>
<h3>Por que alguns vereadores têm poucas presenças?</h3>
<p>Alguns assumiram como suplentes no meio do mandato ou saíram. O cadastro da Câmara não informa as datas com precisão, por isso não calculamos porcentagem e avisamos quando a pessoa só aparece nas listas a partir de certo momento.</p>
<h3>Encontrei um erro. O que faço?</h3>
<p>Veja a página {_a(B + "contato/", "Contato")}: lá está o formulário para reportar erros e o caminho para pedir a correção de um documento oficial. Sobre cookies e dados de quem visita, veja {_a(B + "privacidade/", "Privacidade e termos")}.</p>"""


# ---------------------------------------------------------------- metodologia
def metodologia_html(c):
    B, M, nf, dbr, V = c["BASE"], c["META"], c["nf"], c["dbr"], c.get("V") or {}
    gnome = [g["nome"] for g in M["grupos"]]
    regras = _ul([f"{_e(r['t'])} <span class=\"suave\">→ {_e(gnome[r['g']])}</span>" for r in M["regras"]])
    gdesc = _ul([f"<b>{_e(g['nome'])}:</b> {_e(g['desc'])}" for g in M["grupos"]])

    def conf(chave, rot):
        v = V.get(chave) or {}
        return f"<li>{rot}: <b>{nf(v['iguais'])} de {nf(v['comparados'])}</b> iguais.</li>" if v.get("comparados") else ""
    conferencias = "".join([conf("presenca_relatorio", "Presença de cada vereador contra o relatório oficial “Presença nas sessões” da Câmara"),
                            conf("autoria", "Número de propostas de cada vereador contra a tabela oficial de autoria"),
                            conf("partido", "Partido e situação (em exercício ou não) contra o relatório oficial")])
    atas = V.get("atas") or {}
    atas_txt = (f"<li>Atas em PDF: sorteamos {nf(atas['amostra'])} atas e comparamos a lista de presença escrita com a do sistema; {nf(atas.get('iguais', 0))} eram idênticas. "
                "As duas fontes saem do mesmo sistema da Câmara, então esta conferência não é totalmente independente.</li>") if atas.get("amostra") else ""
    vt = V.get("votos") or {}
    votos_txt = (f"Desde {dbr(M['inicio'])} a Câmara fez {nf(M['total_votacoes_desde_inicio'])} votações, e só em {nf(M['total_votacoes_nominais'])} o voto de cada vereador foi registrado no sistema. "
                 "Nas demais, o sistema não guarda como cada um votou (provavelmente votações simbólicas, mas o sistema não explica). Só as votações com voto individual entram nas contas por vereador.")
    return f"""<p class="eyebrow">Metodologia</p>
<h1>De onde vêm os números e como calculamos</h1>
<p style="font-size:1.1rem">Esta página explica, sem rodeios, de onde vem cada informação do site, como fazemos cada conta e o que ainda não conseguimos conferir. A ideia é que qualquer pessoa possa refazer os números a partir das fontes oficiais.</p>
<h2>As fontes</h2>
{_ul([_a(SAPL, "Sistema de Apoio ao Processo Legislativo (SAPL) da Câmara Municipal de Campinas", True) + ": vereadores, sessões, presenças, votações, propostas e leis. Usamos a API pública do sistema.",
      _a(TCE, "Portal de Transparência Municipal do TCE-SP", True) + ": pagamentos da Prefeitura e de suas entidades, que o Tribunal recebe da própria Prefeitura.",
      _a(PNCP, "Portal Nacional de Contratações Públicas (PNCP)", True) + ": compras, licitações e contratos da Prefeitura e de entidades ligadas."])}
<p>Os dados são copiados todos os dias, e a data da última atualização aparece no rodapé de todas as páginas. Quando uma fonte não responde, o rodapé avisa o que ficou pendente e tentamos de novo mais tarde.</p>
<h2>As cinco marcas</h2>
{_ul([f"<b>{n}:</b> {d}" for n, d in MARCAS])}
<h2>Presença nas sessões</h2>
<p>É o número de sessões em que o nome do vereador aparece na lista de presença oficial, entre {dbr(M['inicio'])} e {dbr(M['ultima_sessao_com_lista'])}. Hoje são {nf(M['total_sessoes_com_lista'])} sessões com lista de presença; as sessões solenes não têm lista.
<b>Não calculamos porcentagem</b>, porque o cadastro da Câmara não informa com precisão quando cada pessoa assumiu ou saiu do mandato, e uma porcentagem faria os suplentes parecerem faltosos. No lugar, mostramos “X de Y sessões” e avisamos quando a pessoa só aparece nas listas a partir de certo momento.</p>
<h2>Como votou</h2>
<p>{votos_txt}</p>
<h2>Propostas e grupos</h2>
<p>Contamos as propostas em que o vereador é autor ou coautor (indicações, requerimentos, moções, projetos e emendas; ofícios e atas ficam de fora). Para o leitor entender o que cada uma é, um programa separa as propostas em {len(gnome)} grupos olhando
<b>só o tipo do documento e as primeiras palavras do texto oficial</b>, com a mesma regra para todos os vereadores. Ele não olha o autor, o partido nem o bairro. A primeira regra da lista abaixo que combinar decide o grupo; o que não combina com nenhuma fica em “Outros”.</p>
{gdesc}
<p>As regras, em ordem:</p>
<ol style="padding-left:22px;display:flex;flex-direction:column;gap:6px">{"".join(f"<li>{_e(r['t'])} <span class='suave'>→ {_e(gnome[r['g']])}</span></li>" for r in M['regras'])}</ol>
<p class="suave">É uma estimativa e erra em alguns casos (por exemplo, abaixo-assinados de moradores ficam em “Outros”). Em cada proposta mostramos a regra que a colocou no grupo, e o link leva ao texto oficial.</p>
<h2>Pedidos repetidos</h2>
<p>Usamos só as indicações (pedidos de obra ou serviço ao prefeito). Um programa lê o texto oficial e tira dele a rua, o bairro e o tipo de pedido, por palavras-chave (“poda”, “tapa-buraco”, “limpeza”). Se o mesmo tipo de pedido aparece para a mesma rua em <b>{c['BUS']['min_repetido']} datas diferentes ou mais</b>, mostramos como repetido; vários pedidos no mesmo dia contam como uma data só.
<b>Pedido repetido não prova que a Prefeitura ignorou o problema</b>: o pedido pode ter sido atendido e o problema voltado, ou ser de moradores diferentes. Texto fora do padrão (sem rua, ou com nome diferente) não entra na contagem, e grafias diferentes da mesma rua podem separar pedidos que deveriam ficar juntos.</p>
<h2>O que virou lei</h2>
<p>Entram as leis, as leis complementares e as emendas à Lei Orgânica publicadas no sistema da Câmara desde {dbr(M['inicio'])}. Cada lei é ligada ao projeto que a originou, e os autores vêm do registro de autoria desse projeto: “vereadores”, “Prefeito” (Executivo) ou “Mesa da Câmara”. O mesmo projeto pode ter vários autores, e cada um é contado. A lei é votada pelos vereadores e sancionada pelo Prefeito, então quem propôs o projeto não é, sozinho, quem fez a lei acontecer.
O tipo de cada lei (nome de rua, data comemorativa, mudança de lei existente…) é uma regra nossa sobre as primeiras palavras do texto oficial. Projetos que não viraram lei ou foram vetados não aparecem.</p>
<h2>Gastos</h2>
<p>“Pago” é a soma dos registros com evento “Valor Pago” no Portal do TCE-SP; valores empenhados e liquidados não entram nos totais. A Prefeitura, a previdência (Camprev), a Fumec, a Rede Mário Gatti, a Setec, a FJPO e a Câmara se pagam entre si, e esse dinheiro aparece nas duas pontas; por isso separamos os repasses entre entidades do que foi pago a quem é de fora (essa lista de entidades é nossa e pode estar incompleta).
Pessoas físicas aparecem somadas, sem nome. Estar entre os maiores recebedores não indica irregularidade: há bancos, tributos, o Tribunal de Justiça e empresas de benefícios dos servidores. O registro não diz o que foi comprado.</p>
<h2>Licitações e contratos</h2>
<p>Mostramos o que o PNCP publica: modalidade, objeto, valor estimado e homologado, órgão e link para o processo. Valor homologado é o valor final da compra, não o que já foi pago (para isso, veja os gastos). O PNCP pode não ter todas as compras. Contratos com valor acima de R$ 1 bilhão (possível erro de digitação ou valor de muitos anos) ficam marcados e não entram nas somas.
Licitação ou contrato não prova irregularidade, nem que o serviço foi feito.</p>
<h2>Conferências que fizemos</h2>
<ul style="padding-left:20px;display:flex;flex-direction:column;gap:8px">{conferencias}{atas_txt}</ul>
<p>“Conferido” não quer dizer que a Câmara não erra: quer dizer que o nosso número é igual ao dela. Para os votos de cada vereador, os valores pagos e as compras não encontramos uma segunda fonte oficial independente, e por isso essas informações têm a marca “não confirmado”.
O detalhe de cada conferência, as diferenças que achamos e os erros nossos que já corrigimos estão na página {_a(B + "#/transparencia", "Transparência")}.</p>
<h2>Dados pessoais</h2>
<p>Mostramos só informações públicas de agentes públicos e de empresas. Não mostramos CPF, RG, endereço de residência, telefone, e-mail nem data de nascimento. Antes de cada atualização, um programa confere o site inteiro procurando esse tipo de dado, e a atualização não é publicada se achar algum. Veja {_a(B + "privacidade/", "Privacidade e termos")}.</p>
<p>Viu algo que não bate? {_a(B + "contato/", "Fale com a gente")}.</p>"""


# ---------------------------------------------------------------- contato
def contato_html(c):
    B = c["BASE"]
    email = c.get("EMAIL") or ""
    mail = f'<li><b>Por e-mail:</b> <a href="mailto:{_e(email)}">{_e(email)}</a>. Descreva o que está errado e a página em que viu.</li>' if email else ""
    return f"""<p class="eyebrow">Contato</p>
<h1>Contato e correções</h1>
<p style="font-size:1.1rem">O Radar Campinas é um projeto independente e <b>não oficial</b>. Se você encontrou um erro, quer sugerir uma melhoria ou tem uma dúvida sobre como um número foi calculado, este é o caminho.</p>
<h2>Como falar com a gente</h2>
<ul style="padding-left:20px;display:flex;flex-direction:column;gap:8px">
<li><b>Reportar um erro:</b> {_a(ISSUE, "abra o formulário", True)}. Ele já pede a página onde você viu o problema, o que está errado e onde podemos conferir (de preferência um link oficial). É preciso ter uma conta gratuita no GitHub. <b>O formulário é público: não escreva dados pessoais (CPF, telefone, endereço).</b></li>
{mail}
</ul>
<h2>O que ajuda a corrigir mais rápido</h2>
{_ul(["O endereço da página em que você viu o número ou o texto.",
      "O que você esperava ver e o que apareceu.",
      "Um link para a fonte oficial (Câmara, TCE-SP ou PNCP) que mostra o dado certo."])}
<h2>Quando o erro está no documento oficial</h2>
<p>Se o número ou o texto que parece errado é igual ao do registro oficial, o erro está na fonte, e só o órgão que publicou pode corrigi-lo. Nesse caso, procure a {_a(SAPL, "Câmara Municipal de Campinas", True)} (para propostas, votos e leis), o {_a(TCE, "Portal do TCE-SP", True)} (para pagamentos) ou o {_a(PNCP, "PNCP", True)} (para compras e contratos). Nós atualizamos o site todos os dias e a correção chega junto.</p>
<h2>Se uma informação sobre você aparece aqui</h2>
<p>Todos os dados são públicos e vêm de órgãos oficiais, e os textos das propostas são copiados como estão no registro da Câmara. Se você acha que alguma informação sua não devia aparecer, use o formulário acima ou escreva para o e-mail, dizendo a página e o motivo. Veja também {_a(B + "privacidade/", "Privacidade e termos")}.</p>
<h2>O que não fazemos</h2>
{_ul(["Não falamos em nome da Câmara, da Prefeitura, de partidos ou de candidatos.",
      "Não damos nota, não opinamos e não afirmamos que alguém agiu mal ou que houve irregularidade.",
      "Não aceitamos pedidos para mudar um dado oficial: o dado é o que a fonte publica."])}
<p>Quer entender melhor os números? Leia a {_a(B + "metodologia/", "Metodologia")}.</p>"""


# ---------------------------------------------------------------- privacidade e termos
def privacidade_html(c):
    B = c["BASE"]
    gc, email, ads = bool(c.get("GC")), c.get("EMAIL") or "", bool(c.get("ADS_CLIENTE"))
    terceiros = ("o <b>Cloudflare</b> (que protege e entrega o site), o servidor da <b>Hostinger</b> onde ele fica, o <b>Google Fonts</b> (que entrega a fonte das letras), "
                 "o site da <b>Câmara Municipal</b> (de onde vêm as fotos dos vereadores)" + (", o <b>GoatCounter</b> (contagem de visitas)" if gc else "") + (" e o <b>Google</b> (anúncios)" if ads else ""))
    lede = ("Em resumo: o site não pede cadastro e não guarda dados de quem o visita. "
            + ("O próprio site não cria cookies, mas os anúncios do Google usam cookies (veja “Anúncios” abaixo)." if ads else "Ele não usa cookies.") + " Mostramos só informações públicas.")
    medicao = ("Contamos quantas pessoas visitam cada página com o <b>GoatCounter</b>, uma ferramenta que não usa cookies e foi feita para não identificar quem visita (só contagens, como página, país e tipo de aparelho)."
               if gc else "Não medimos visitas com ferramentas de rastreamento.")
    anuncios = ("""<h2>Anúncios</h2>
""" + _ul(["Para ajudar a cobrir os custos, o site mostra anúncios do <b>Google AdSense</b>, sempre marcados como “Publicidade” e separados do conteúdo.",
           "<b>Cookies de anúncios.</b> O Google e seus parceiros usam cookies e identificadores para mostrar anúncios e medir o resultado deles, inclusive anúncios personalizados com base nas suas visitas a este e a outros sites. Este site não recebe esses dados.",
           "<b>Como evitar anúncios personalizados:</b> em " + _a("https://myadcenter.google.com/", "Minha Central de Anúncios do Google", True) + ". Para saber como o Google usa esses dados: " + _a("https://policies.google.com/technologies/ads", "políticas de publicidade do Google", True) + ".",
           "<b>Nós não escolhemos os anúncios.</b> Eles não têm relação com o conteúdo do site e não representam apoio ou opinião sobre vereadores, partidos ou candidatos."])) if ads else ""
    corrigir_mail = f" Se preferir não usar o GitHub, escreva para <a href=\"mailto:{_e(email)}\">{_e(email)}</a>." if email else ""
    return f"""<p class="eyebrow">Privacidade e termos</p>
<h1>Privacidade e termos de uso</h1>
<p style="font-size:1.1rem">{lede}</p>
<h2>O que o site coleta</h2>
{_ul(["<b>Nada seu.</b> Não há cadastro, login nem formulário, e o próprio site não cria cookies. " + medicao,
      "<b>Servidores de terceiros veem o seu acesso.</b> Como qualquer site, o endereço de internet (IP) de quem acessa pode ser registrado por quem entrega os arquivos: " + terceiros + ". Cada um tem a sua própria política de privacidade.",
      "<b>Links para fora.</b> Ao clicar em um link para a Câmara, o TCE-SP, o PNCP ou o Apoia.se, você sai deste site e passa a valer a política do site de destino."])}
{anuncios}
<h2>Que informações aparecem aqui</h2>
{_ul(["<b>Só dados públicos</b> de órgãos oficiais: Câmara Municipal de Campinas, Tribunal de Contas do Estado de São Paulo (TCE-SP) e Portal Nacional de Contratações Públicas (PNCP).",
      "<b>Não mostramos</b> CPF, RG, endereço de residência, telefone, e-mail nem data de nascimento. Antes de cada atualização, um programa confere o site inteiro procurando esse tipo de dado, e a atualização não é publicada se achar algum.",
      "<b>Pessoas físicas</b> que recebem pagamentos públicos aparecem somadas, sem nome. Empresas aparecem com o nome registrado no CNPJ.",
      "Os textos oficiais das propostas são copiados como estão no registro da Câmara. Eles podem citar nomes e ruas, porque é assim que o documento original foi publicado."])}
<h2>Quer corrigir ou tirar algo?</h2>
<p>Se encontrar um erro, ou se alguma informação sua aparecer aqui e você achar que não devia, use o formulário de {_a(B + "contato/", "Contato")}. Ele abre um formulário no GitHub (é preciso ter uma conta gratuita lá). <b>Não escreva dados pessoais no formulário: ele é público.</b>{corrigir_mail}</p>
<p class="suave">Quando o erro é do próprio documento oficial, o caminho é pedir a correção ao órgão que o publicou. Os erros nossos que já corrigimos ficam anotados na página {_a(B + "#/transparencia", "Transparência")}.</p>
<h2>Termos de uso</h2>
{_ul(["<b>Este site não é oficial</b> e não tem ligação com a Câmara, a Prefeitura, partidos ou candidatos. É uma leitura independente de dados públicos.",
      "<b>Não damos nota nem opinião</b> e não afirmamos que alguém agiu bem ou mal, nem que houve irregularidade.",
      "<b>Pode haver erros.</b> Os números são calculados a partir de dados oficiais e algumas classificações são estimativas (as marcas mostram quais). Para qualquer decisão importante, confira o documento original pelo link que acompanha cada informação.",
      "<b>Os dados podem estar atrasados.</b> Mostramos a data da última atualização no rodapé de todas as páginas.",
      "O site é oferecido <b>sem garantia</b>, e os responsáveis não respondem por decisões tomadas com base nele."])}
<h2>Apoio financeiro</h2>
<p>O site é gratuito{', e os anúncios ajudam a pagar os custos' if ads else ' e não tem anúncios'}. Quem quiser pode apoiar pelo <b>Apoia.se</b>. O pagamento acontece lá: este site não recebe nem guarda dados de quem apoia.</p>"""
