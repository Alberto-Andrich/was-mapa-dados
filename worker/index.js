import { comCorpo } from './corpos.js';
import { porteiro, ehOficial, linguaDoTeaser, teaser, desvioDeIdioma, confere, ABERTURA } from './porteiro.js';
import { contaVisita, painel, ehDoPainel, entrada } from './contagem.js'; // 26/12/2026: visitas do site, ferramentas/painel-visitas-2026-12-26/LEIA.md
import PAINEL_HTML from './painel-html.js';
export { ContagemWAS } from './contagem-cofre.js'; // não apagar esta linha: sem ela a Cloudflare recusa o envio
import { boasVindas, ehBoasVindas } from './boas-vindas.js'; // 1/1/2027: boas-vindas da newsletter, ferramentas/boas-vindas-2027-01-01/LEIA.md
export { BoasVindasWAS } from './boas-vindas.js'; // idem: não apagar
import { copiaUnica } from './cofre-paginas.js'; // 1/1/2027: uma cópia das páginas para o mundo inteiro
import { comArquivos, arquivoWf, ROTA_WF } from './arquivos-wf.js'; // 1/1/2027: CSS e JS do Webflow pelo nosso domínio
import { altDestino } from './alts-destinos.js';
import * as rss from './rss.js'; // 26/12/2026: RSS nas 4 línguas, ferramentas/rss-2026-12-26/LEIA.md
import { POR_TEXTO } from './alts.js'; // 25/12/2026: alt em português no CMS -> língua da lista
/* WAS · Worker was-mapa-dados com a rota de contagens do CMS (ligado em 13/12/2026, 14h55, por pedido do Alberto).
   AINDA NÃO ESTÁ NO AR. Só entra quando o Alberto tiver criado o segredo WEBFLOW_TOKEN
   (token SÓ DE LEITURA do CMS) e der a ordem. Ver dev/worker-cms/LEIA.md.

   O que faz:
   - GET /v1/cms/contagens-1.json → contagens tiradas direto da API do Webflow (itens PUBLICADOS),
     com cache de 10 min na borda da Cloudflare. Formato no LEIA.
   - Qualquer outro caminho → o mesmo de hoje: os arquivos estáticos do repositório (env.ASSETS).
   - Sem o segredo, ou se a API falhar, a rota responde 503 {"erro":...} e o site usa o comportamento atual.
   O token nunca sai do Worker: não vai para o navegador, nem para o repositório, nem para logs. */

const SITE = '5c8fb586e1e6032286bcf1ef';
const COLECOES = {
  destinos: '6b0837c81c01a8c7356ac72e',
  exploradores: '6b0837c0a87db1ef502abe95',
  aventureiros: '64deae254b5dc28b3180428d',
  livros: '64deae254b5dc28b318043cb',
  fotos: '6b0864edea876988e92d6130',
  galerias: '64deae254b5dc28b318043cd',
  radar: '6b0980a99af63138cccd2430',
  perrengues: '6b0a4414927d38441aee179b',
  descobertas: '6b0aca1b35836e83e4c4dfc8',
  filmes: '6b11bc15e113e6af2fe53f4d',
  expedicoesHistoricas: '6b1914422cd4eee437582df2',
  categoriasGuias: '6b1a5d8df97222441280ace6',
  territorios: '64deae254b5dc28b31804340'
};
// Opções do campo Continente (Destinos) → rótulos atuais
const CONTINENTES = {
  'f4da0caf1f775c104b6fbc06bc609dd1': 'América do Sul',
  'b1781d39465414bac2f2d14da0d8927e': 'América Central e Caribe',
  '238e0940e5cb58e657aef7cd81ef2c80': 'América do Norte',
  '8c4a3d02468585a110b74708155c59ae': 'Europa',
  'd52c4bb953694d98fa3dccaf1a298af1': 'África',
  '0a3cdd631394d6dfc8e90c02ad27061a': 'Ásia',
  '001e999a9102628208e64ba8dbaa8d37': 'Oceania',
  '3dee4ad1453cb4ddf175fb591c7b9ac8': 'Antártida'
};
const ROTA = '/v1/cms/contagens-1.json';
// 13/12 18h05 (Alberto): lista de todos os destinos para o rodízio da home (o Webflow só põe 100 na lista da página)
const ROTA_DEST = '/v1/cms/destinos-home-1.json';
const ROTA_EXPL = '/v1/cms/exploradores-home-1.json';
// 14/12 (Alberto): Perrengues e Descobertas da home pela Cloudflare (antes a home baixava a pagina da colecao do Webflow)
const ROTA_SERIE = '/v1/cms/serie-home-1.json';
// 14/12 (Alberto): Biblioteca da home com TODOS os livros com capa (a lista do Webflow so trazia 100)
const ROTA_LIVROS = '/v1/cms/livros-home-1.json';
// 14/12 09h30 (Alberto): complemento da pagina Biblioteca (livros alem do 100o de cada estante)
const ROTA_BIB = '/v1/cms/livros-bib-1.json';
// 14/12 10h20 (Alberto): levantamento livros x perfis (so leitura, para a fila; nao e usado pelo site)
const ROTA_CRUZ = '/v1/cms/cruzamento-livros-1.json';
const norm = t => String(t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/<[^>]+>/g, ' ').replace(/&[a-z#0-9]+;/g, ' ').replace(/[^a-z0-9]+/g, ' ').trim();
async function cruzamento(token) {
  const [livros, expl] = await Promise.all([todosPublicados(COLECOES.livros, token, LOCALES.pt), todosPublicados(COLECOES.exploradores, token, LOCALES.pt)]);
  const L = livros.map(it => ({ id: it.id, s: it.fieldData.slug, n: it.fieldData.name, nn: norm(it.fieldData.name), a: norm(it.fieldData['autor-es']) })).filter(b => b.nn.length >= 6);
  const out = [];
  for (const it of expl) {
    const f = it.fieldData || {}, corpo = f.corpo || '', txt = ' ' + norm(corpo) + ' ';
    const refs = new Set(Array.isArray(f['livros-para-ler']) ? f['livros-para-ler'] : f['livros-para-ler'] ? [f['livros-para-ler']] : []);
    const nf = norm(f.name), emRaw = [...corpo.matchAll(/<(em|i|cite)\b[^>]*>([\s\S]*?)<\/\1>/gi)].map(m => m[2].replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').trim());
    const emN = emRaw.map(t => ' ' + norm(t) + ' ');
    const titulo = L.filter(b => !refs.has(b.id) && (b.nn.includes(' ') || b.nn.length >= 10) && emN.some(t => t.includes(' ' + b.nn + ' '))).map(b => b.s);
    const autor = L.filter(b => !refs.has(b.id) && !titulo.includes(b.s) && nf.includes(' ') && b.a.includes(nf)).map(b => b.s);
    const em = [...new Set(emRaw.filter((t, i) => t.length >= 10 && t.split(' ').length >= 2 && !L.some(b => emN[i].includes(' ' + b.nn + ' '))))].slice(0, 12);
    out.push({ id: it.id, ri: [...refs], s: f.slug, n: f.name, ja: refs.size, r: L.filter(b => refs.has(b.id)).map(b => b.s), titulo, autor, em });
  }
  return { v: 1, gerado: new Date().toISOString(), livros: L.length, perfis: expl.length, lid: Object.fromEntries(L.map(b => [b.s, b.id])), itens: out };
}
// 14/12 15h40 (Alberto 15h31): lista leve de aventureiros publicados, para repor cards de "Outros exploradores e aventureiros" sem repetir os de "Continue a aventura"
const ROTA_AVC = '/v1/cms/aventureiros-cards-1.json';
async function aventureirosCards(token) {
  const it = await todosPublicados(COLECOES.aventureiros, token, LOCALES.pt);
  return { v: 1, itens: it.filter(x => x.fieldData && x.fieldData.publicar !== false && x.fieldData.foto && x.fieldData.foto.url).map(x => ({ s: x.fieldData.slug, n: x.fieldData.name, f: x.fieldData.foto.url.includes('6b0958f0403e40f0086938cc') ? 'https://was-mapa-dados.albertoandrich.workers.dev/v1/leves/lp-retrato-960.webp' : x.fieldData.foto.url })) };
}
// 14/12 22h55: resumo compacto dos aventureiros (Laços de aventura), sem abrir paginas
const ROTA_AVR = '/v1/cms/aventureiros-resumo-1.json';
async function aventureirosResumo(token) {
  const it = await todosPublicados(COLECOES.aventureiros, token, LOCALES.pt);
  const tx = h => String(h || '').replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, ' ').replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
  return { v: 1, itens: it.filter(x => x.fieldData && x.fieldData.publicar !== false).map(x => { const f = x.fieldData; return { s: f.slug, n: f.name, r: f.resumo || '', t: tx(f.corpo || f['texto-de-apresentacao-rtf'] || f['texto-de-apresentacao']).slice(0, 1500) }; }) };
}
// 15/12 01h05: frase (resumo) dos aventureiros por idioma, para "Outros exploradores e aventureiros"
const ROTA_AVF = '/v1/cms/aventureiros-frases-1.json';
async function aventureirosFrases(token, lg) {
  const it = await todosPublicados(COLECOES.aventureiros, token, LOCALES[lg] || LOCALES.pt);
  const o = {}; it.forEach(x => { const f = x.fieldData || {}; if (f.slug && f.resumo && f.publicar !== false) o[f.slug] = f.resumo; });
  return { v: 1, l: lg, f: o };
}
// 14/12 12h10 (Alberto): livros nos perfis de aventureiros: os do proprio autor (ate 4, sorteio) e livros de temas ligados
const ROTA_LPERF = '/v1/cms/livros-perfil-1.json';
const CAT_EST = { polo: 'Polos e gelo', artic: 'Polos e gelo', antart: 'Polos e gelo', gelo: 'Polos e gelo', ocean: 'Oceanos e navegação', naveg: 'Oceanos e navegação', vela: 'Oceanos e navegação', mar: 'Oceanos e navegação', mergulh: 'Oceanos e navegação', montanh: 'Montanhas', escalad: 'Montanhas', alpin: 'Montanhas', avia: 'Aviação', voo: 'Aviação', sert: 'Sertão e povos indígenas', indigen: 'Sertão e povos indígenas', amazon: 'Sertão e povos indígenas', cienc: 'Ciência e natureza', natur: 'Ciência e natureza', cavern: 'Ciência e natureza', desert: 'Desertos e grandes travessias', travess: 'Desertos e grandes travessias' };
async function livrosPerfil(token, lg, slug) {
  const [av, ex, bib] = await Promise.all([todosPublicados(COLECOES.aventureiros, token, LOCALES.pt), todosPublicados(COLECOES.exploradores, token, LOCALES.pt), livrosBib(token, lg)]);
  const a = av.find(i => i.fieldData && i.fieldData.slug === slug) || ex.find(i => i.fieldData && i.fieldData.slug === slug);
  if (!a) return { v: 1, s: slug, autor: [], rel: [] };
  const f = a.fieldData, nome = norm(f.name);
  const ptBib = lg === 'pt' ? bib : await livrosBib(token, 'pt');
  const autorPt = new Map(ptBib.itens.map(b => [b.s, norm(b.a)]));
  const autor = bib.itens.filter(b => nome.includes(' ') && (autorPt.get(b.s) || '').includes(nome));
  const meus = new Set(autor.map(b => b.s));
  const e2 = ex.find(i => i.fieldData && i.fieldData.slug === slug);
  const ids = new Set(e2 && Array.isArray(e2.fieldData['livros-para-ler']) ? e2.fieldData['livros-para-ler'] : []);
  const livrosPt = await todosPublicados(COLECOES.livros, token, LOCALES.pt);
  const ligados = new Set(livrosPt.filter(b => ids.has(b.id)).map(b => b.fieldData.slug));
  const temas = new Set(autor.map(b => ptBib.itens.find(x => x.s === b.s)).filter(Boolean).map(b => b.e).filter(e => e && e !== 'Autores da casa'));
  const txt = norm(Object.entries(f).filter(([k, v]) => typeof v === 'string' && v.length < 700 && !/slug|url|seo|link|foto|img/.test(k)).map(([, v]) => v).join(' '));
  for (const k in CAT_EST) if (txt.includes(k)) temas.add(CAT_EST[k]);
  const ePt = new Map(ptBib.itens.map(b => [b.s, b.e]));
  const PAL = new Set(norm(txt + ' ' + (f.corpo || '').slice(0, 60000)).split(' ').filter(w => w.length >= 6));
  const ptTx = new Map(ptBib.itens.map(b => [b.s, norm(b.n + ' ' + b.pq + ' ' + b.a)]));
  const nota = sl => [...new Set((ptTx.get(sl) || '').split(' ').filter(w => w.length >= 6))].filter(w => PAL.has(w)).length;
  let rel = bib.itens.filter(b => !meus.has(b.s) && b.f && ePt.get(b.s) !== 'Autores da casa').map(b => Object.assign({ lg: ligados.has(b.s) ? 1 : 0, sc: nota(b.s) + (temas.has(ePt.get(b.s)) ? 2 : 0) }, b));
  rel.sort((x, y) => (y.lg - x.lg) || (y.sc - x.sc));
  rel = rel.filter((b, i) => b.lg || (b.sc >= 4 && i < 16));
  return { v: 1, s: slug, n: f.name, temas: [...temas], autor, rel };
}
const ESTANTES = { c42b7d7eccdca26bf7b78515294b40d2: 'Autores da casa', da2960730b78536beeea6994a04f43df: 'Polos e gelo', f0cf54daa593a122924fa1bde9d51f39: 'Oceanos e navegação', b8aa2b5a1c74195e8f365637c432619e: 'Montanhas', '15c8e8d3e6624434e2e811519e37e284': 'Aviação', '9f21f68aefa99a1f2322fd7c8468c6b6': 'Sertão e povos indígenas', '9061f0b28f49b7c76d8cc55fe1f12d42': 'Ciência e natureza', cbc2c6ded2213135bd532655de6e64ca: 'Desertos e grandes travessias' };
const LOCALES = { pt: '64deae2f4b5dc28b318084c2', en: '6b084c5316d65d07bf2c66dc', es: '6b084c5316d65d07bf2c66dd', fr: '6b0db0cbbd280a2da6c9d11f' };
// rótulo original da opção no CMS (o script da home traduz a partir dele)
const CONT_ORIG = { 'b1781d39465414bac2f2d14da0d8927e': 'América Central' };
const CACHE_S = 600;

async function todosPublicados(colId, token, loc) {
  const itens = [];
  for (let off = 0; off < 5000; off += 100) {
    // endereço com cópia do próprio Webflow (até 5 minutos): resposta guardada não gasta o limite de pedidos por minuto. Se falhar, o endereço de sempre.
    const pega = casa => fetch(`https://${casa}.webflow.com/v2/collections/${colId}/items/live?limit=100&offset=${off}` + (loc ? `&cmsLocaleId=${loc}` : ''), {
      headers: { authorization: `Bearer ${token}`, accept: 'application/json' }
    });
    let r = await pega('api-cdn').catch(() => null); if (!r || !r.ok) r = await pega('api');
    if (!r.ok) throw new Error(`webflow ${r.status} em ${colId}`);
    const j = await r.json();
    itens.push(...(j.items || []));
    const total = (j.pagination && j.pagination.total) || 0;
    if (off + 100 >= total) break;
  }
  return itens;
}

const conta = (arr, f) => arr.reduce((m, it) => { for (const k of f(it)) if (k) m[k] = (m[k] || 0) + 1; return m; }, {});
const lista = s => String(s || '').split(',').map(x => x.trim()).filter(Boolean);

async function montar(token) {
  const out = { v: 1, gerado: new Date().toISOString(), fonte: 'Webflow CMS (itens publicados)', total: {}, por: {} };
  const dados = {};
  await Promise.all(Object.entries(COLECOES).map(async ([nome, id]) => {
    dados[nome] = await todosPublicados(id, token);
    out.total[nome] = dados[nome].length;
  }));
  out.por.destinosPorContinente = conta(dados.destinos, it => [CONTINENTES[it.fieldData.continente] || 'sem continente']);
  out.por.exploradoresPorCategoria = conta(dados.exploradores, it => lista(it.fieldData.categorias));
  out.por.guiasPorCategoria = Object.fromEntries(dados.categoriasGuias.map(c => [c.fieldData.slug, (c.fieldData.guias || []).length]));
  out.por.destinosSemCategoriaDeGuia = (() => {
    const usados = new Set(dados.categoriasGuias.flatMap(c => c.fieldData.guias || []));
    return dados.destinos.filter(d => !usados.has(d.id)).map(d => d.fieldData.slug);
  })();
  return out;
}

async function destinosHome(token, lg) {
  const itens = await todosPublicados(COLECOES.destinos, token, LOCALES[lg] || LOCALES.pt);
  return { v: 1, l: lg, gerado: new Date().toISOString(), itens: itens.map(it => {
    const f = it.fieldData || {}, fo = f['foto-principal'] || {};
    return { s: f.slug, n: f.name, c: CONT_ORIG[f.continente] || CONTINENTES[f.continente] || '', cat: f.categorias || '', r: f.resumo || '', f: fo.url || '', alt: (POR_TEXTO[fo.alt] && POR_TEXTO[fo.alt][lg]) || fo.alt || altDestino(f.slug, fo.url, lg) || f.name || '' };
  }).filter(x => x.s && x.n) };
}

// Crédito da primeira figura do corpo (para cards sem crédito em ge-creditos): do primeiro trecho que cita autor/licença até o fim
function credito(html) {
  const m = /<figcaption[^>]*>([\s\S]*?)<\/figcaption>/i.exec(html || '');
  if (!m) return '';
  const t = m[1].replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
  const p = t.split(/(?<=\.)\s+/);
  const i = p.findIndex(x => /(Foto|Photo|Fotograf|Domínio público|Dominio público|Domaine public|Public domain|CC[ -]?BY|CC0|Wikimedia|Imagem|Image)/i.test(x));
  return i < 0 ? '' : p.slice(i).join(' ').slice(0, 200);
}

async function exploradoresHome(token, lg) {
  const itens = await todosPublicados(COLECOES.exploradores, token, LOCALES[lg] || LOCALES.pt);
  return { v: 1, l: lg, gerado: new Date().toISOString(), itens: itens.map(it => {
    const f = it.fieldData || {}, fo = f['foto-principal'] || {};
    // 24/12/2026: perfil sem foto no CMS usa a foto do Worker (foto-de-compartilhamento-worker, cópia de 800 px) e o alt da 1ª foto do corpo. Quem tem foto no CMS não muda.
    const alt1 = (/<img[^>]*\salt=(['"])([\s\S]*?)\1/.exec(f.corpo || '') || [])[2] || '';
    return { s: f.slug, n: f.name, k: f['kicker-do-card'] || f.categorias || '', r: f.resumo || '', f: fo.url || fotoWorker(f), alt: fo.alt || (fo.url ? '' : alt1.replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, '&')), cr: credito(f.corpo), p: f.paises || '', o: f.ordem == null ? '' : String(f.ordem), d: f['publicado-em'] || '' };
  }).filter(x => x.s && x.n && x.f) };
}

async function serieHome(token, lg, c) {
  const itens = await todosPublicados(COLECOES[c], token, LOCALES[lg] || LOCALES.pt);
  return { v: 1, c, l: lg, gerado: new Date().toISOString(), itens: itens.map(it => {
    const f = it.fieldData || {}, fo = f['foto-principal'] || {}, ic = f['icone-do-cabecalho'] || {};
    const cl = /href="(https:\/\/commons\.wikimedia\.org[^"]+)"/.exec(f.corpo || '');
    return { s: f.slug, n: f.name, r: f.resumo || '', m: f.quando || '', f: fo.url || '', alt: fo.alt || '', cr: (f['credito-da-foto-principal'] || '').replace(/^(Fotos?|Imagem|Gravura|Pintura|Ilustração|Litografia|Desenho|Mapa|Photo|Image)\s*:\s*/i, ''), cl: cl ? cl[1] : '', ic: ic.url || '' };
  }).filter(x => x.s && x.n) };
}

async function livrosHome(token, lg) {
  const itens = await todosPublicados(COLECOES.livros, token, LOCALES[lg] || LOCALES.pt);
  return { v: 1, l: lg, gerado: new Date().toISOString(), itens: itens.filter(it => it.fieldData && it.fieldData['tem-capa-do-livro'] && it.fieldData.publicar !== false).map(it => {
    const f = it.fieldData, c = f['img-thumb-1x1-600x600'] || {};
    return { s: f.slug, n: f.name, a: f['autor-es'] || '', e: ESTANTES[f.estante] || '', pq: f['por-que-ler'] || '', c: c.url || '', i: f['edicao-em-portugues'] || '', cr: f['credito-da-foto-do-card'] || '', d: !!f['destaque-na-home'] };
  }).filter(x => x.s && x.n && x.c) };
}

// 24/12/2026: livro sem imagem no CMS usa a foto do Worker (campo de texto foto-de-compartilhamento-worker), na cópia de 800 px.
// Quem tem imagem no CMS não muda. Desfazer: tirar esta linha e o fotoWorker(f) de livrosBib.
const fotoWorker = f => { const u = String(f['foto-de-compartilhamento-worker'] || '').trim(); return u.startsWith('https://') ? u.replace(/-1600\.webp(?=$|\?)/, '-800.webp') : ''; };
async function livrosBib(token, lg) {
  const itens = await todosPublicados(COLECOES.livros, token, LOCALES[lg] || LOCALES.pt);
  return { v: 1, l: lg, gerado: new Date().toISOString(), itens: itens.filter(it => it.fieldData && it.fieldData.publicar !== false).map(it => {
    const f = it.fieldData, fo = f['foto-do-card-livre'] || {}, c = f['img-thumb-1x1-600x600'] || {};
    return { s: f.slug, n: f.name, e: ESTANTES[f.estante] || '', a: f['autor-es'] || '', y: f.ano || '', pq: f['por-que-ler'] || '', i: f['edicao-em-portugues'] || '', cr: f['credito-da-foto-do-card'] || '', h: f['link-do-card'] || '', f: fo.url || c.url || fotoWorker(f), o: typeof f['ordem-na-estante'] === 'number' ? f['ordem-na-estante'] : 9999 };
  }).filter(x => x.s && x.n) };
}

function json(obj, status = 200, extra = {}) {
  return new Response(JSON.stringify(obj), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'access-control-allow-origin': '*', ...extra }
  });
}

// 22/12/2026 (chat 72, pedido do Alberto 09h39): endereço próprio de cada nota do Plantão, para o WhatsApp e as redes mostrarem a foto e o título da nota.
// /v1/c/<id>?l=pt|en|es|fr&e=1 (e=1: volta ao espelho). Quem abre no navegador cai direto na nota em /news-now#n-<id>. Desfazer: tirar esta função e a linha que a chama.
const ESC = t => String(t || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
async function notaCompartilhada(url, env) {
  const id = decodeURIComponent(url.pathname.slice('/v1/c/'.length)).replace(/[^A-Za-z0-9_-]/g, '').slice(0, 80);
  const l = ['en', 'es', 'fr'].includes(url.searchParams.get('l')) ? url.searchParams.get('l') : 'pt';
  const base = url.searchParams.get('e') === '1' ? 'https://was-mirror.webflow.io' : 'https://www.worldadventuresociety.org';
  let nota = null;
  try { nota = ((await (await env.ASSETS.fetch(new Request(url.origin + '/v1/plantao/notas.json'))).json()).notas || []).find(n => n.id === id) || null; } catch (e) {}
  const t = nota && nota.t && (nota.t[l] || nota.t.pt) || {};
  const nome = { pt: 'Plantão WAS', en: 'WAS Newswire', es: 'Plantão WAS', fr: 'Fil WAS' }[l];
  const destino = base + (l === 'pt' ? '' : '/' + l) + '/news-now' + (nota ? '#n-' + id : '');
  const img = url.origin + (nota && nota.img ? '/v1/plantao/img/' + encodeURIComponent(nota.img) + '-960.webp' : '/v1/teaser/og/plantao.jpg');
  const desc = (Array.isArray(t.resumo) ? t.resumo[0] : t.resumo) || '';
  const tit = t.titulo || nome;
  const h = '<!doctype html><html lang="' + (l === 'pt' ? 'pt-BR' : l) + '"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + ESC(tit) + ' · ' + nome + '</title>'
    + '<meta name="robots" content="noindex, follow"><link rel="canonical" href="' + ESC(destino.split('#')[0]) + '"><meta name="description" content="' + ESC(desc.slice(0, 300)) + '">'
    + '<meta property="og:type" content="article"><meta property="og:site_name" content="World Adventure Society"><meta property="og:title" content="' + ESC(tit) + '"><meta property="og:description" content="' + ESC(desc.slice(0, 300)) + '"><meta property="og:image" content="' + ESC(img) + '"><meta property="og:url" content="' + ESC(url.origin + url.pathname + url.search) + '"><meta name="twitter:card" content="summary_large_image">'
    + '<meta http-equiv="refresh" content="1;url=' + ESC(destino) + '"><script>location.replace(' + JSON.stringify(destino) + ')</script></head><body style="background:#0b1017;color:#fff;font:18px Arial,sans-serif;padding:40px"><a style="color:#fff" href="' + ESC(destino) + '">' + ESC(tit) + '</a></body></html>';
  return new Response(h, { headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'public, max-age=300', 'access-control-allow-origin': '*' } });
}

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    if (ehBoasVindas(url)) return boasVindas(req, url, env);
    if (ehOficial(url.hostname) && url.pathname.startsWith(ROTA_WF)) return arquivoWf(req, url, ctx, copiaUnica(env, req.cf));
    if (ehOficial(url.hostname) && !url.pathname.startsWith('/v1/')) {
      if (ehDoPainel(url)) return painel(req, url, env, { confere, html: PAINEL_HTML, entrada, ctx });
      const r = comArquivos(await comCorpo(await porteiro(req, url, Date.now(), ctx, rss, String(env.WAS_SEGURAR || '').trim() === '1', copiaUnica(env, req.cf)), url, env));  // 27/12: corpo das reportagens do Worker no código da página
      contaVisita(req, url, r, env, ctx, ABERTURA); // não espera nem lança erro: a página já está pronta
      return r;
    }
    const previa = linguaDoTeaser(url.pathname); if (previa && !ehOficial(url.hostname)) return desvioDeIdioma(req, url, url.searchParams.get('pais') || (req.cf && req.cf.country)) || teaser(req, previa, false); // ensaio do teaser em workers.dev, fora do Google
    if (url.pathname.startsWith('/v1/c/')) return notaCompartilhada(url, env);
    const dest = url.pathname === ROTA_DEST, expl = url.pathname === ROTA_EXPL, serie = url.pathname === ROTA_SERIE, livros = url.pathname === ROTA_LIVROS, bib = url.pathname === ROTA_BIB;
    if (url.pathname === ROTA_LPERF) { if (!env.WEBFLOW_TOKEN) return json({ erro: 'sem token' }, 503); const sl = (url.searchParams.get('s') || '').replace(/[^a-z0-9-]/g, '').slice(0, 80), lgp = LOCALES[url.searchParams.get('l')] ? url.searchParams.get('l') : 'pt'; const ch = new Request(url.origin + ROTA_LPERF + '?s=' + sl + '&l=' + lgp + '&c=4'); const g = await caches.default.match(ch); if (g) return g; try { const r = json(await livrosPerfil(env.WEBFLOW_TOKEN, lgp, sl), 200, { 'cache-control': 'public, max-age=' + CACHE_S }); ctx.waitUntil(caches.default.put(ch, r.clone())); return r; } catch (e) { return json({ erro: 'api indisponível' }, 503, { 'cache-control': 'no-store' }); } }
    if (url.pathname === ROTA_AVF) { if (!env.WEBFLOW_TOKEN) return json({ erro: 'sem token' }, 503); const lg = ['pt','en','es','fr'].includes(url.searchParams.get('l')) ? url.searchParams.get('l') : 'pt'; const ch = new Request(url.origin + ROTA_AVF + '?c=1&l=' + lg); const g = await caches.default.match(ch); if (g) return g; try { const r = json(await aventureirosFrases(env.WEBFLOW_TOKEN, lg), 200, { 'cache-control': 'public, max-age=' + CACHE_S }); ctx.waitUntil(caches.default.put(ch, r.clone())); return r; } catch (e) { return json({ erro: 'api indisponível' }, 503, { 'cache-control': 'no-store' }); } }
    if (url.pathname === ROTA_AVR) { if (!env.WEBFLOW_TOKEN) return json({ erro: 'sem token' }, 503); const ch = new Request(url.origin + ROTA_AVR + '?c=1'); const g = await caches.default.match(ch); if (g) return g; try { const r = json(await aventureirosResumo(env.WEBFLOW_TOKEN), 200, { 'cache-control': 'public, max-age=' + CACHE_S }); ctx.waitUntil(caches.default.put(ch, r.clone())); return r; } catch (e) { return json({ erro: 'api indisponível' }, 503, { 'cache-control': 'no-store' }); } }
    if (url.pathname === ROTA_AVC) { if (!env.WEBFLOW_TOKEN) return json({ erro: 'sem token' }, 503); const ch = new Request(url.origin + ROTA_AVC + '?c=1'); const g = await caches.default.match(ch); if (g) return g; try { const r = json(await aventureirosCards(env.WEBFLOW_TOKEN), 200, { 'cache-control': 'public, max-age=' + CACHE_S }); ctx.waitUntil(caches.default.put(ch, r.clone())); return r; } catch (e) { return json({ erro: 'api indisponível' }, 503, { 'cache-control': 'no-store' }); } }
    if (url.pathname === ROTA_CRUZ) { if (!env.WEBFLOW_TOKEN) return json({ erro: 'sem token' }, 503); try { return json(await cruzamento(env.WEBFLOW_TOKEN), 200, { 'cache-control': 'no-store' }); } catch (e) { return json({ erro: String(e.message || e) }, 503, { 'cache-control': 'no-store' }); } }
    if (url.pathname !== ROTA && !dest && !expl && !serie && !livros && !bib) return env.ASSETS.fetch(req);
    const sc = ['perrengues', 'descobertas'].includes(url.searchParams.get('c')) ? url.searchParams.get('c') : 'perrengues';
    if (!env.WEBFLOW_TOKEN) return json({ erro: 'sem token' }, 503, { 'cache-control': 'no-store' });
    const lg = LOCALES[url.searchParams.get('l')] ? url.searchParams.get('l') : 'pt';
    const cache = caches.default;
    const chave = new Request(url.origin + (dest ? ROTA_DEST + '?c=3&l=' + lg : expl ? ROTA_EXPL + '?c=4&l=' + lg : serie ? ROTA_SERIE + '?c=' + sc + '&l=' + lg : livros ? ROTA_LIVROS + '?l=' + lg : bib ? ROTA_BIB + '?l=' + lg : ROTA));
    // 23/12/2026: entrega a cópia guardada na hora e refaz a lista por trás (antes, quem chegava com a cópia vencida esperava mais de 8 s)
    const refaz = async () => {
      const corpo = bib ? await livrosBib(env.WEBFLOW_TOKEN, lg) : livros ? await livrosHome(env.WEBFLOW_TOKEN, lg) : serie ? await serieHome(env.WEBFLOW_TOKEN, lg, sc) : dest ? await destinosHome(env.WEBFLOW_TOKEN, lg) : expl ? await exploradoresHome(env.WEBFLOW_TOKEN, lg) : await montar(env.WEBFLOW_TOKEN);
      const c = json(corpo, 200, { 'cache-control': 'public, max-age=86400', 'x-was-t': String(Date.now()) });
      await cache.put(chave, c.clone());
      return c;
    };
    const entrega = r => { const s = new Response(r.body, r); s.headers.set('cache-control', `public, max-age=${CACHE_S}`); return s; };
    const guardado = await cache.match(chave);
    if (guardado) {
      if (Date.now() - Number(guardado.headers.get('x-was-t') || 0) > CACHE_S * 1000) ctx.waitUntil(refaz().catch(() => {}));
      return entrega(guardado);
    }
    try {
      return entrega(await refaz());
    } catch (e) {
      return json({ erro: 'api indisponível' }, 503, { 'cache-control': 'no-store' });
    }
  }
};
