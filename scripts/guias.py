"""Guias em linguagem simples (conteúdo original do site), publicados em /guias/.

Cada guia é texto escrito para o morador comum, com os números reais do site quando ajudam. Regras gerais citadas vêm da
Constituição e de leis federais, com link para o texto oficial; onde a regra é local, o texto diz "em regra" e aponta a Lei Orgânica.
"""

CF = "https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm"
LAI = "https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm"
LIC = "https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm"
L4320 = "https://www.planalto.gov.br/ccivil_03/leis/l4320.htm"
SAPL = "https://sapl.campinas.sp.leg.br"


def _a(u, t):
    return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'


def o_que_faz(c):
    B, M, nf, dbr = c["BASE"], c["META"], c["nf"], c["dbr"]
    return f"""<p>Muita gente procura o vereador para conseguir consulta médica, emprego ou o conserto da rua. Parte disso o vereador pode ajudar a cobrar, mas não pode fazer. Entender a diferença ajuda a cobrar a pessoa certa.</p>
<h2>As duas funções principais</h2>
<p><b>Fazer leis sobre assuntos da cidade.</b> A {_a(CF, "Constituição")} (artigo 30) dá ao município o poder de legislar sobre temas de interesse local. É a Câmara que discute e vota essas leis: regras de uso de espaços públicos, datas do calendário, nomes de ruas, programas municipais, o orçamento da cidade, entre outras.</p>
<p><b>Fiscalizar a Prefeitura.</b> O artigo 31 da Constituição diz que a fiscalização do município é feita pela Câmara, com a ajuda do Tribunal de Contas. O vereador pode pedir informações ao Executivo, acompanhar contratos e gastos, fazer audiências e julgar as contas do prefeito.</p>
<h2>O que o vereador não faz</h2>
<p>Quem executa obras e serviços é a Prefeitura. O vereador não manda tapar buraco, não contrata médico e não decide qual rua será asfaltada primeiro. O que ele pode fazer é <b>pedir</b>, por meio de um documento chamado indicação, e acompanhar a resposta.</p>
<p>Também há assuntos em que só o prefeito pode propor lei, como a criação de cargos, o salário dos servidores e a organização das secretarias. E há temas que não são da cidade: segurança pública, por exemplo, é em grande parte responsabilidade do governo do estado.</p>
<h2>O que dá para medir (e o que não dá)</h2>
<p>Neste site você vê, para cada vereador, a presença nas sessões, os votos registrados e as propostas apresentadas desde {dbr(M['inicio'])}. Já são {nf(M['total_sessoes_com_lista'])} sessões com lista de presença.</p>
<p>Esses números mostram atividade registrada, não a qualidade do mandato. Atendimento à população, reuniões em bairros, trabalho nas comissões e negociações não aparecem. Por isso o site não dá nota nem faz ranking.</p>
<h2>Como cobrar</h2>
<p>Comece sabendo quem propôs o quê: na {_a(B + "vereadores/", "lista de vereadores")} há uma página para cada um. Se o seu problema é de obra ou serviço, registre também o pedido no canal de atendimento da Prefeitura, que é quem executa. E guarde o número do protocolo: ele é a sua prova de que pediu.</p>"""


def documentos(c):
    B, nf = c["BASE"], c["nf"]
    return f"""<p>A Câmara usa nomes que parecem iguais para quem não trabalha lá. Cada um tem um efeito muito diferente. Saber qual é qual evita achar que uma coisa foi decidida quando foi só pedida.</p>
<h2>Indicação: um pedido</h2>
<p>É uma sugestão enviada ao prefeito para que faça uma obra ou um serviço: poda de árvore, lombada, limpeza de terreno, conserto de calçada. A Prefeitura <b>não é obrigada</b> a atender. É o tipo de documento mais comum na cidade, e é dele que o site tira os {_a(B + "pedidos-repetidos/", "pedidos repetidos para a mesma rua")}.</p>
<h2>Requerimento: uma cobrança ou um pedido formal</h2>
<p>Serve para pedir informações à Prefeitura, pedir providências internas da Câmara, propor audiências e outras medidas. Quando é um pedido de informação aprovado, o Executivo tem o dever de responder, dentro do prazo previsto nas regras locais.</p>
<h2>Moção: uma opinião da Câmara</h2>
<p>Registra apoio, aplauso, repúdio ou pesar. Não cria obrigação para ninguém. Uma moção de aplauso a uma entidade é uma homenagem, não um repasse de dinheiro.</p>
<h2>Projeto de lei: a proposta de uma regra</h2>
<p>Se aprovado pelos vereadores e sancionado pelo prefeito, vira lei e passa a valer para todos. Há também o projeto de lei complementar (assuntos que exigem maioria maior) e a emenda à Lei Orgânica, que muda a principal lei do município.</p>
<h2>Decreto legislativo e resolução</h2>
<p>São decisões que a própria Câmara toma sem precisar do prefeito, como conceder um título de cidadão ou mudar as regras internas de funcionamento.</p>
<h2>Como o site agrupa tudo isso</h2>
<p>Para facilitar a leitura, separamos as {nf(c['GR']['total_propostas'])} propostas em poucos grupos: pedidos de melhoria, perguntas e cobranças, homenagens, propostas de lei e outros. A regra olha só o tipo do documento e as primeiras palavras do texto oficial, e é igual para todos os vereadores. Os detalhes estão na {_a(B + "metodologia/", "metodologia")}.</p>
<p>Uma observação sobre quantidade: apresentar muitas indicações não é o mesmo que ter muitos problemas resolvidos. O número mostra quanto se pediu, não quanto foi feito.</p>"""


def vira_lei(c):
    B, nf, L, dbr, M = c["BASE"], c["nf"], c["LEIS"], c["dbr"], c["META"]
    o = L["por_origem"]
    dias = sorted(i["dias"] for i in L["itens"] if i.get("dias") is not None and i["dias"] >= 0)
    med = dias[len(dias) // 2] if dias else 0
    return f"""<p>Entre uma ideia e uma lei há várias etapas. O caminho abaixo é o comum nas câmaras municipais brasileiras. Os detalhes (prazos, comissões, número de votos) estão na Lei Orgânica e no Regimento Interno de cada cidade, que podem ser consultados no {_a(SAPL, "sistema da Câmara de Campinas")}.</p>
<h2>1. Apresentação</h2>
<p>Um vereador, a Mesa da Câmara, o prefeito ou, em alguns casos, os próprios eleitores (iniciativa popular, com o apoio de pelo menos 5% do eleitorado, segundo o artigo 29 da {_a(CF, "Constituição")}) apresentam o projeto.</p>
<h2>2. Comissões</h2>
<p>O texto passa por comissões temáticas. A de constituição e justiça verifica se o projeto é legal; outras analisam o mérito, como orçamento, saúde ou transporte. Elas podem sugerir mudanças, chamadas emendas.</p>
<h2>3. Plenário</h2>
<p>Os vereadores discutem e votam. Muitas votações são simbólicas (quem concorda permanece como está), e nesses casos não fica registrado o voto de cada um. Só nas votações nominais dá para saber quem votou a favor ou contra.</p>
<h2>4. Sanção ou veto</h2>
<p>Aprovado, o projeto vai ao prefeito, que pode sancionar (concordar) ou vetar (recusar, no todo ou em parte). Pelo modelo da Constituição, há um prazo de 15 dias úteis, e o silêncio vale como sanção. A Câmara pode derrubar o veto pelo voto da maioria dos seus membros.</p>
<h2>5. Publicação</h2>
<p>A lei é publicada no Diário Oficial e passa a valer na data que ela mesma indicar.</p>
<h2>O que os dados de Campinas mostram</h2>
<p>Desde {dbr(M['inicio'])}, o sistema da Câmara registra <b>{nf(L['n'])}</b> leis e leis complementares: {nf(o.get('V', 0))} nasceram de projetos de vereadores e {nf(o.get('E', 0))} de projetos do prefeito. Metade delas levou até <b>{nf(med)} dias</b> entre a apresentação do projeto e a data da lei. Uma parte grande das leis propostas por vereadores dá nome a ruas e praças ou cria datas comemorativas, o que é legítimo, mas diferente de criar um serviço.</p>
<p>A lista completa, com autor e projeto de origem, está em {_a(B + "leis/", "O que virou lei")}.</p>"""


def pedir_conserto(c):
    B, nf, BUS = c["BASE"], c["nf"], c["BUS"]
    cats = {}
    for p in BUS["pedidos"]:
        if p.get("s") == "IND" and p.get("c") is not None:
            cats[p["c"]] = cats.get(p["c"], 0) + 1
    top = sorted(cats.items(), key=lambda x: -x[1])[:5]
    lista = "".join(f"<li>{BUS['categorias'][k]}: {nf(n)} pedidos</li>" for k, n in top)
    return f"""<p>Buraco, mato alto, poste apagado, árvore caindo. Há mais de um caminho para pedir solução, e usar mais de um ajuda.</p>
<h2>1. Registre direto na Prefeitura</h2>
<p>A Prefeitura é quem executa o serviço. Use o canal de atendimento ao cidadão, informe o endereço com número ou ponto de referência, descreva o problema, anexe fotos se puder e <b>guarde o protocolo</b>.</p>
<h2>2. Procure um vereador</h2>
<p>O vereador pode apresentar uma indicação, que é um pedido formal ao prefeito. Ela não obriga a Prefeitura a fazer, mas deixa o problema registrado em documento público, com data.</p>
<h2>3. Veja se já pediram</h2>
<p>Antes de pedir, vale digitar o nome da rua na busca da {_a(B, "página inicial")}. Você vê os pedidos já feitos, por quem e quando. Se o mesmo pedido aparece em várias datas, isso é uma informação útil para levar à sua conversa, com um cuidado: <b>pedido repetido não prova que a Prefeitura ignorou</b>. O serviço pode ter sido feito e o problema voltado.</p>
<h2>4. Se não houver resposta</h2>
<p>Faça um pedido de informação com base na {_a(LAI, "Lei de Acesso à Informação")}: pergunte se o serviço está programado, para quando e, se não for feito, por quê. Há também a ouvidoria do município.</p>
<h2>O que mais se pede em Campinas</h2>
<p>Entre as indicações dos vereadores que lemos, estes são os assuntos mais frequentes:</p>
<ul>{lista}</ul>
<p>A classificação é feita por um programa, a partir de palavras do texto, e pode errar. Os {_a(B + "bairros/", "números por bairro")} ajudam a ver o que se pede perto de você.</p>"""


def gastos(c):
    B, nf, G = c["BASE"], c["nf"], c["GAS"]
    bi = lambda v: f"R$ {v / 1e9:.2f} bilhões".replace(".", ",")
    return f"""<p>Portais de transparência mostram três valores para a mesma compra, e somar os três é o erro mais comum. Eles são etapas, previstas na {_a(L4320, "Lei 4.320 de 1964")}.</p>
<h2>Empenhado: o dinheiro foi reservado</h2>
<p>O órgão separa parte do orçamento para uma despesa. Ainda não saiu nada do caixa, e o empenho pode ser reduzido ou cancelado.</p>
<h2>Liquidado: o serviço ou produto foi conferido</h2>
<p>A administração verifica que a entrega aconteceu (por exemplo, com a nota fiscal atestada) e reconhece a dívida.</p>
<h2>Pago: o dinheiro saiu</h2>
<p>É o valor efetivamente transferido ao credor. Nas somas deste site usamos <b>só o pago</b>.</p>
<h2>O cuidado com repasses</h2>
<p>Uma cidade tem várias entidades: Prefeitura, previdência, fundações, autarquias, Câmara. Elas transferem dinheiro umas às outras, e a mesma quantia aparece nas duas pontas. Por isso separamos o que ficou entre as entidades do que foi pago a quem é de fora: no período coberto, são {bi(G['terceiros_total'])} pagos a terceiros.</p>
<h2>Como não tirar conclusão errada</h2>
<p>Um fornecedor com valor alto pode ser um banco, o recolhimento de tributos, a empresa de coleta de lixo ou de vale-alimentação dos servidores. O registro do pagamento também não descreve em detalhe o que foi comprado. Para isso, é preciso olhar o contrato ou a licitação.</p>
<p>Estar entre os maiores recebedores <b>não indica irregularidade</b>. Os números estão em {_a(B + "gastos/", "Gastos")}, com a fonte: o Portal de Transparência Municipal do Tribunal de Contas do Estado.</p>"""


def licitacao(c):
    B, nf, LICD = c["BASE"], c["nf"], c["LICD"]
    mods = "".join(f"<li>{m['nome']}: {nf(m['n'])}</li>" for m in sorted(LICD["modalidades"], key=lambda x: -x["n"])[:5])
    return f"""<p>Quando um órgão público compra, ele não escolhe livremente de quem. A regra geral, na {_a(LIC, "Lei 14.133 de 2021")}, é fazer uma disputa aberta. Há exceções, e elas têm nome.</p>
<h2>Pregão</h2>
<p>Usado para bens e serviços comuns, que podem ser descritos por padrões de mercado. Vence em geral quem oferece o menor preço ou o maior desconto. Hoje costuma ser eletrônico.</p>
<h2>Concorrência</h2>
<p>Usada em contratações mais complexas, como obras e serviços especiais de engenharia. Pode considerar técnica além do preço.</p>
<h2>Dispensa</h2>
<p>A lei permite contratar sem disputa em situações listadas no artigo 75: valores baixos, emergências, alguns casos específicos. O órgão precisa justificar.</p>
<h2>Inexigibilidade</h2>
<p>Quando a disputa é impossível, conforme o artigo 74: um fornecedor exclusivo, um artista consagrado, um profissional de notória especialização.</p>
<h2>Dispensa e inexigibilidade são irregulares?</h2>
<p>Não. São previstas em lei. O que se pode verificar é se a justificativa existe e se o preço é compatível, e isso está no processo de cada contratação.</p>
<h2>Em Campinas</h2>
<p>As modalidades com mais publicações da Prefeitura e de entidades ligadas, no portal nacional de contratações, são:</p>
<ul>{mods}</ul>
<p>Cada compra tem link para o processo em {_a(B + "licitacoes/", "Licitações e contratos")}. O valor homologado é o resultado da compra, não o que já foi pago, e o portal pode não ter todas as contratações.</p>"""


def acesso(c):
    B = c["BASE"]
    return f"""<p>Se um dado não está neste site nem no portal oficial, você pode pedir. A {_a(LAI, "Lei de Acesso à Informação (12.527 de 2011)")} vale para União, estados e municípios, incluindo câmaras de vereadores.</p>
<h2>Quem pode pedir</h2>
<p>Qualquer pessoa. Não é preciso explicar o motivo do pedido.</p>
<h2>Onde pedir</h2>
<p>No serviço de informação ao cidadão (SIC ou e-SIC) do órgão que tem o dado. Para leis, votos e gastos da Câmara, procure a Câmara. Para obras, contratos e serviços, a Prefeitura.</p>
<h2>Prazos</h2>
<p>Se a informação não puder ser entregue na hora, o órgão tem até <b>20 dias</b> para responder, prorrogáveis por mais 10 com justificativa. Se negar, deve explicar por quê, e você pode recorrer.</p>
<h2>Como escrever um bom pedido</h2>
<p>Seja específico: diga o assunto, o período e o formato. Compare:</p>
<p>Vago: “Quero saber sobre as obras do meu bairro.”<br>Específico: “Solicito a lista das obras de pavimentação contratadas para o bairro X entre janeiro de 2025 e hoje, com valor, empresa, número do contrato e prazo previsto, em planilha.”</p>
<p>Faça um assunto por pedido e guarde o protocolo.</p>
<h2>Antes de pedir</h2>
<p>Veja se já está publicado. Presença, votos e propostas dos vereadores estão reunidos aqui em {_a(B + "vereadores/", "páginas por vereador")}, e as compras em {_a(B + "licitacoes/", "licitações")}. Cada item tem o link para a fonte oficial.</p>"""


# (endereço, título, descrição, função do texto)
GUIAS = [
    ("o-que-faz-um-vereador", "O que faz um vereador (e o que não faz)", "Entenda as funções de um vereador, o que depende da Prefeitura e como acompanhar um mandato em Campinas.", o_que_faz),
    ("indicacao-requerimento-mocao", "Indicação, requerimento, moção e projeto de lei", "A diferença entre os documentos da Câmara em linguagem simples: o que é pedido, o que é opinião e o que vira regra.", documentos),
    ("como-um-projeto-vira-lei", "Como um projeto vira lei na cidade", "As etapas de um projeto de lei municipal, da apresentação à sanção, com os números de Campinas.", vira_lei),
    ("como-pedir-conserto-na-sua-rua", "Como pedir um conserto na sua rua", "Passo a passo para pedir obra ou serviço, acompanhar a resposta e ver o que já foi pedido para a sua rua.", pedir_conserto),
    ("empenhado-liquidado-pago", "Empenhado, liquidado e pago: como ler um gasto", "O que significam as três etapas do gasto público e os cuidados para não tirar conclusão errada.", gastos),
    ("licitacao-dispensa-inexigibilidade", "Licitação, dispensa e inexigibilidade", "Como a Prefeitura compra: o que é pregão, concorrência, dispensa e inexigibilidade.", licitacao),
    ("como-pedir-informacao-publica", "Como pedir uma informação pública", "Como usar a Lei de Acesso à Informação para pedir dados da Câmara e da Prefeitura, com prazos e exemplo.", acesso),
]
