"use strict";
/* Página "Privacidade e termos" e o link "Reportar erro" (leva às Issues do GitHub com a página atual já preenchida). */
const REPO_ISSUES = "https://github.com/radarcampinas/radarcampinas/issues/new";

function urlReportarErro() {
  const pagina = location.href;
  const corpo = `**Página onde vi o erro:** ${pagina}\n\n**O que está errado:**\n\n\n**Qual seria o certo / onde posso conferir (link oficial):**\n\n\n_Não escreva dados pessoais (CPF, telefone, endereço) neste formulário: ele é público._`;
  return `${REPO_ISSUES}?template=erro-nos-dados.md&title=${encodeURIComponent("Erro nos dados: ")}&body=${encodeURIComponent(corpo)}`;
}

/* mantém o link do rodapé apontando para a página em que a pessoa está */
function atualizarLinkReportar() {
  document.querySelectorAll("a[data-reportar]").forEach(a => { a.href = urlReportarErro(); });
}

/* ---- medição de visitas (só se SITE.goatcounter estiver preenchido) ---- */
function medirPagina() {
  if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({path: location.pathname + location.hash});
}
function iniciarMedicao() {
  const cod = ((window.SITE || {}).goatcounter || "").trim();
  if (!/^[a-z0-9-]{2,40}$/i.test(cod) || document.getElementById("gc-script")) return;
  window.goatcounter = {no_onload: true, allow_local: false};
  const s = document.createElement("script");
  s.id = "gc-script"; s.async = true; s.src = "https://gc.zgo.at/count.js";
  s.dataset.goatcounter = `https://${cod}.goatcounter.com/count`;
  s.onload = medirPagina;
  document.head.appendChild(s);
}
const emailContato = () => { const e = ((window.SITE || {}).contatoEmail || "").trim(); return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e) ? e : ""; };
const temMedicao = () => /^[a-z0-9-]{2,40}$/i.test(((window.SITE || {}).goatcounter || "").trim());
