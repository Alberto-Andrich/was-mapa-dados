"""Gera porteiro.js (cópia de worker/porteiro.js com as decisões de 25/12/2026). Não mexe em worker/.
Uso, na raiz do repo: python3 -B ferramentas/decisoes-2026-12-25/porteiro/monta.py [porteiro de origem]
Se worker/porteiro.js tiver mudado, rode de novo: cada trecho de origem tem de existir UMA vez; se não, para sem gravar."""
import os, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..')
t = open(sys.argv[1] if len(sys.argv) > 1 else R + '/worker/porteiro.js', encoding='utf-8').read()
if 'RETIDAS' in t: raise SystemExit('esta origem já tem as decisões de 25/12: nada a fazer')
def uma(a, d):
    global t
    if t.count(a) != 1: raise SystemExit(f'NADA GRAVADO: {t.count(a)} vez(es) na origem: {a[:90]}')
    t = t.replace(a, d)

BLOCO = r'''// ===== Decisões do Alberto, 25/12/2026, 19h37. Guia e como desfazer: ferramentas/decisoes-2026-12-25/LEIA.md =====
// 1) Histórias de "Uma foto, uma história" fora do ar até ficarem certas: vão para a página da série. Voltar uma: tirar o nome daqui.
const RETIDAS = 'um-amigo-na-fronteira|caiaque-vs-lava|escoltado-no-iemen';
// 2) Ferramenta de roteiros escondida (endereço novo e os antigos em português): vai para Rotas e caminhos. Voltar: ROTEIROS = null.
const ROTEIROS = 'itineraries|roteiros';
// 3) Facebook antigo: com FACEBOOK vazio, o ícone sai do rodapé e dos dados estruturados. Página nova: escrever o endereço dela aqui, e o ícone volta.
const FACEBOOK = '';
// 4) Guias no Google: 'desligado' = como hoje; 'brando' = só os liberados no mapa do site; 'firme' = os outros também com noindex, follow.
//    Com a lista vazia nada liga, para um engano não esconder todos. LIBERADOS: o fim do endereço (/destinations/petra -> petra), um por linha. Vale nas 4 línguas.
const GUIAS = 'desligado';
const LIBERADOS = new Set(`
`.split(/\s+/).filter(Boolean));

const HIST_FORA = new RegExp('^(/(?:en|es|fr))?/historias/(?:' + RETIDAS + ')/?$'), LINK_HIST = new RegExp('/historias/(?:' + RETIDAS + ')/?(?:[?#]|$)');
const ROT_FORA = ROTEIROS ? new RegExp('^(/(?:en|es|fr))?/(?:world|mundo-was)/(?:' + ROTEIROS + ')/?$') : /^\b$/, LINK_ROT = ROTEIROS ? new RegExp('/(?:world|mundo-was)/(?:' + ROTEIROS + ')/?(?:[?#]|$)') : /^\b$/;
const semRetidas = p => { let m = p.match(HIST_FORA); if (m) return vai((m[1] || '') + '/world/one-photo-one-story', 302, { 'cache-control': 'no-store' }); m = p.match(ROT_FORA); return m ? vai((m[1] || '') + '/world/routes-and-trails', 302, { 'cache-control': 'no-store' }) : null; };
const GUIA = /^(?:\/(?:en|es|fr))?\/destinations\/([^\/]+)\/?$/;
const guiaRetido = p => { const m = p.match(GUIA); return !!m && LIBERADOS.size > 0 && !LIBERADOS.has(m[1]); };
const marcaGuia = (r, p) => { if (GUIAS !== 'firme' || r.status !== 200 || !guiaRetido(p)) return r; const s = new Response(r.body, r); s.headers.set('x-robots-tag', 'noindex, follow'); return s; };
// links das páginas: história retida e ícone do Facebook saem; roteiros sai de menu e rodapé, e no resto passa a apontar para Rotas e caminhos
const TIRA_HIST = { element(e) { if (LINK_HIST.test(e.getAttribute('href') || '')) e.remove(); } };
const TIRA_ROT = { element(e) { if (LINK_ROT.test(e.getAttribute('href') || '')) e.remove(); } };
const MUDA_ROT = { element(e) { const h = e.getAttribute('href') || ''; if (LINK_ROT.test(h)) e.setAttribute('href', h.replace(/\/(?:world|mundo-was)\/[^?#]*/, '/world/routes-and-trails')); } };
const FACE = 'https?:\\\\?/\\\\?/(?:[a-z-]+\\.)?facebook\\.com\\\\?/worldadventuresociety\\\\?/?', EH_FACE = new RegExp('^' + FACE + '(?:[?#]|$)', 'i');
const TROCA_FACE = { element(e) { if (!EH_FACE.test(e.getAttribute('href') || '')) return; if (FACEBOOK) e.setAttribute('href', FACEBOOK); else if (/icon/i.test(e.getAttribute('class') || '')) e.remove(); else e.removeAndKeepContent(); } };
const q = s => new RegExp(s, 'gi'), FQ = '"' + FACE + '"';
const ldSemFace = x => FACEBOOK ? x.replace(q(FQ), () => JSON.stringify(FACEBOOK)) : x.replace(q('("sameAs"\\s*:\\s*)' + FQ), '$1[]').replace(q(',\\s*' + FQ), '').replace(q(FQ + '\\s*,?\\s*'), '');
const limpaLd = () => { let b = ''; return { text(c) { b += c.text; if (!c.lastInTextNode) return c.remove(); const n = b; b = ''; c.replace(new RegExp(FQ, 'i').test(n) ? ldSemFace(n) : n, { html: true }); } }; };
// nas listas de histórias (página da série, autores e fim de cada história), sai o cartão inteiro, com o texto antigo que ele traz. Lê a página duas vezes, por isso só nelas.
const COM_CARTOES = /^(?:\/(?:en|es|fr))?\/(?:world\/one-photo-one-story|autores\/[^\/]+|historias\/[^\/]+)\/?$/;
export async function semCartoes(r, url) {
  if (!COM_CARTOES.test(url.pathname) || typeof HTMLRewriter === 'undefined' || r.status !== 200 || !/^text\/html/i.test(r.headers.get('content-type') || '')) return r;
  try {
    const t = await r.clone().text(), fora = new Set(), pilha = []; let n = 0, k = 0;
    if (!new RegExp('/historias/(?:' + RETIDAS + ')').test(t)) return r;
    await new HTMLRewriter()
      .on('.w-dyn-item', { element(e) { pilha.push(n++); e.onEndTag(() => { pilha.pop(); }); } })
      .on('a[href*="/historias/"]', { element(e) { if (pilha.length && LINK_HIST.test(e.getAttribute('href'))) fora.add(pilha[pilha.length - 1]); } })
      .transform(new Response(t)).text();
    return new HTMLRewriter().on('.w-dyn-item', { element(e) { if (fora.has(k++)) e.remove(); } }).transform(r);
  } catch (e) { return r; }
}

'''
uma('export function completa(r, url, ensaio) {', BLOCO + 'export function completa(r, url, ensaio) {')
uma(".on('a[data-slug]', CARTAO)", ".on('a[data-slug]', CARTAO).on('a[href*=\"/historias/\"]', TIRA_HIST)\n"
    "      .on('nav a[href*=\"itineraries\"], nav a[href*=\"roteiros\"], footer a[href*=\"itineraries\"], footer a[href*=\"roteiros\"], [class*=\"menu\"] a[href*=\"itineraries\"], [class*=\"menu\"] a[href*=\"roteiros\"], [class*=\"footer\"] a[href*=\"itineraries\"], [class*=\"footer\"] a[href*=\"roteiros\"]', TIRA_ROT).on('a[href*=\"itineraries\"], a[href*=\"roteiros\"]', MUDA_ROT) // esta ordem: a segunda troca o endereço\n"
    "      .on('a[href*=\"facebook.com/worldadventuresociety\" i]', TROCA_FACE).on('script[type=\"application/ld+json\"]', limpaLd())")
uma("FORA.test(p) || GERAIS.test(p) ? '' : b;", "FORA.test(p) || GERAIS.test(p) || HIST_FORA.test(p) || ROT_FORA.test(p) || (GUIAS !== 'desligado' && guiaRetido(p)) ? '' : b;")
uma("return semApoio(p) || semFora(p) || semGerais(p) || semVazia(p) || completa(await umH1(await pagina(req, url, ctx), url), url, false);",
    "return semApoio(p) || semFora(p) || semGerais(p) || semRetidas(p) || semVazia(p) || marcaGuia(completa(await semCartoes(await umH1(await pagina(req, url, ctx), url), url), url, false), p);")
uma("const d = semApoio(p) || semFora(p) || semGerais(p) || semVazia(p); if (d) return d;", "const d = semApoio(p) || semFora(p) || semGerais(p) || semRetidas(p) || semVazia(p); if (d) return d;")
uma("completa(await umH1(url.searchParams.has('ensaio-cache') ? await pagina(req, url, ctx) : await fetch(req), url), url, true)", "completa(await semCartoes(await umH1(url.searchParams.has('ensaio-cache') ? await pagina(req, url, ctx) : await fetch(req), url), url), url, true)")
open(A + '/porteiro.js', 'w', encoding='utf-8').write(t); print('porteiro.js', len(t.encode()), 'bytes')
