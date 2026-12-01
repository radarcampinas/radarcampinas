"use strict";
/* Espaços de anúncio do Google AdSense. Só aparecem com window.ANUNCIOS.cliente E o número do espaço preenchidos (config.js).
   Cada espaço vem marcado como "Publicidade" e separado do conteúdo, para não ser confundido com dados oficiais. */

function clienteAnuncios() {
  const c = ((window.ANUNCIOS || {}).cliente || "").trim();
  return /^ca-pub-\d{10,20}$/.test(c) ? c : "";
}
const temAnuncios = () => !!clienteAnuncios();

function espacoAnuncio(nome) {
  const cli = clienteAnuncios(), slot = String((((window.ANUNCIOS || {}).espacos) || {})[nome] || "").trim();
  if (!cli || !/^\d{6,20}$/.test(slot)) return "";
  return `<aside class="anuncio" aria-label="Publicidade"><span class="anuncio-rot">Publicidade</span>
    <ins class="adsbygoogle" style="display:block" data-ad-client="${cli}" data-ad-slot="${slot}" data-ad-format="auto" data-full-width-responsive="true"></ins></aside>`;
}

/* garante o script do AdSense (o index.html já traz a tag quando configurado; isto cobre o caso de ela faltar) e ativa os espaços novos da página */
function ativarAnuncios() {
  const cli = clienteAnuncios();
  if (!cli) return;
  if (!document.querySelector('script[src*="pagead2.googlesyndication.com"]')) {
    const s = document.createElement("script");
    s.async = true; s.crossOrigin = "anonymous";
    s.src = `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${cli}`;
    document.head.appendChild(s);
  }
  document.querySelectorAll("ins.adsbygoogle:not([data-adsbygoogle-status]):not([data-ativado])").forEach(el => {
    el.dataset.ativado = "1";
    try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) { /* bloqueador de anúncios: ignora */ }
  });
}
