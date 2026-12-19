"""Conteúdo próprio de cada página de vereador: onde e o que pediu, presença mês a mês, votos contrários e leis.

Tudo calculado dos JSON do site, com a mesma regra para todos. Não há nota nem comparação entre vereadores.
"""
import collections
import html as _html

SAPL = "https://sapl.campinas.sp.leg.br"
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]


def _e(s):
    return _html.escape(str(s if s is not None else ""), quote=True)


def _mes(k):
    return f"{MESES[int(k[5:7]) - 1]} de {k[:4]}"


def _lista(itens):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in itens) + "</ul>"


def detalhe(c, v, GR, VOT):
    nf, dbr, BUS, LEIS = c["nf"], c["dbr"], c["BUS"], c["LEIS"]
    nome = _e(v["nome"])
    partes = []

    # pedidos: tipos e bairros
    idx = BUS["pids"].index(v["id"]) if v["id"] in BUS["pids"] else None
    meus = [p for p in BUS["pedidos"] if idx is not None and idx in p["a"]]
    if sum(1 for p in meus if p.get("c") is not None) >= 5:
        cats = collections.Counter(BUS["categorias"][p["c"]] for p in meus if p.get("c") is not None).most_common(5)
        bairros = collections.Counter(p["bai"].title() for p in meus if p.get("bai")).most_common(8)
        sozinho = sum(1 for p in meus if len(p["a"]) == 1)
        partes.append(f"<h2>Os assuntos que {nome} levou à Câmara</h2><p>Lemos {nf(len(meus))} propostas com autoria de {nome}; {nf(sozinho)} delas assinadas sem coautor. O assunto é identificado por um programa, a partir das palavras do texto, e pode errar (estimativa). "
                      f"O mais frequente é <b>{_e(cats[0][0].lower())}</b>, com {nf(cats[0][1])} propostas.</p>"
                      + _lista(f"{_e(k)}: <b>{nf(n)}</b>" for k, n in cats))
        if bairros:
            partes.append(f"<h2>Bairros mais citados nessas propostas</h2><p>O bairro é lido do texto oficial por um programa, que pode errar. O primeiro da lista é {_e(bairros[0][0])}.</p>"
                          + _lista(f"{_e(k)}: {nf(n)} propostas" for k, n in bairros))

    # presença e propostas por mês
    gv = GR["por_vereador"].get(str(v["id"]))
    if gv:
        linhas = []
        for i, k in enumerate(GR["meses"]):
            tot, pres = gv["pres_mes"][i]
            props = sum(gv["prop_mes"][i])
            if tot or props:
                linhas.append(f"<tr><td>{_mes(k)}</td><td>{nf(pres)} de {nf(tot)}</td><td>{nf(props)}</td></tr>")
        if linhas:
            partes.append("<h2>Mês a mês</h2><p>Sessões com presença registrada e propostas apresentadas em cada mês. Meses de recesso têm poucas sessões ou nenhuma.</p>"
                          "<table><thead><tr><th>Mês</th><th>Presença</th><th>Propostas</th></tr></thead><tbody>" + "".join(linhas) + "</tbody></table>")

    # votos contrários
    meus_votos = VOT["votos"].get(str(v["id"]), {})
    contra = sorted((x for x in VOT["votacoes"] if meus_votos.get(str(x["id"])) == "C"), key=lambda x: x["d"], reverse=True)
    if contra:
        partes.append(f"<h2>Quando votou contra</h2><p>{nome} votou contra em {nf(len(contra))} votações com registro individual. As mais recentes:</p>"
                      + _lista(f'{dbr(x["d"])} · <a href="{SAPL}/materia/{x["m"]}" target="_blank" rel="noopener">{_e(x["n"])}</a>: resultado {_e((x.get("r") or "não informado").lower())}, '
                               f'{nf(x["s"])} a favor e {nf(x["c"])} contra.' for x in contra[:6]))

    # leis
    leis = sorted((l for l in LEIS["itens"] if v["id"] in l["v"]), key=lambda l: l["d"], reverse=True)
    if leis:
        partes.append(f"<h2>Leis com autoria de {nome}</h2><p>{nf(len(leis))} no período, como autor ou coautor. As mais recentes:</p>"
                      + _lista(f'<a href="{SAPL}/norma/{l["i"]}" target="_blank" rel="noopener">{_e(l["n"])}</a> — {_e(c["LEIS"]["tipos"][l["k"]].lower())}.' for l in leis[:8]))
    return "\n".join(partes)
