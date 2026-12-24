# Burocracia de viagem: passar de 203 para 213 (bloco 2)

Preparado em 24/12/2026. Nada foi publicado, nem gravado no Webflow, nem enviado ao GitHub.

**Entram:** Aruba, Curaçao, Sint Maarten, Caribe Neerlandês, Bermudas, Ilhas Cayman, Ilhas Virgens Britânicas, Turcas e Caicos, Gibraltar, Malvinas/Falkland. Leitura e dúvidas: `SEGUNDA-LEITURA-BLOCO2.md`.

## 1. Arquivos a enviar (todos novos)
Primeiro envio:
- `v1/burocracia/burocracia-1.0.23.js`
- `v1/burocracia/territorios-2.json` (14 fichas: as 4 do bloco 1, iguais, e as 10 novas)
- `v1/burocracia/territorios-2.geojson`
- `v1/burocracia/minimapas-territorios-2.json`

Segundo envio (depois de conferir que os de cima abrem no Worker):
- `ferramentas/burocracia/bloco2.py`, `SEGUNDA-LEITURA-BLOCO2.md` e este arquivo

Mudar `ferramentas/burocracia/` dispara a rotina `burocracia.yml`; ela só reescreve `dados.json` e `paises.geojson`, que a página não usa.

## 2. Webflow (rodapé livre das páginas, `set_page_freeform_code`)
Reler o rodapé de cada página antes de gravar. Só muda o número da versão; o resto fica igual.
| Página | Id | Antes | Depois |
|---|---|---|---|
| /travel-requirements | 6b2740e198044dd0f43c036a | `burocracia-1.0.22.js` | `burocracia-1.0.23.js` |
| 8 fichas (Nepal, Tanzânia, Argentina, Islândia, Quênia, Austrália, Indonésia, Canadá) | nomes dos arquivos em `backup-webflow/burocracia-201-2026-12-24/` | `burocracia-1.0.22.js` | `burocracia-1.0.23.js` |
| Peru e Chile | 6b274145fdab2014a65c7c7f, 6b2741487c0444bf13872a19 | não mexer | não mexer |

Se alguma ainda estiver em 1.0.20 ou 1.0.21, pode ir direto para 1.0.23.
Guardar o antes e o depois em `backup-webflow/burocracia-213-2026-12-24/`.
A página principal já basta: os territórios abrem em `/travel-requirements?pais=aw` (cw, sx, bq, bm, ky, vg, tc, gi, fk).
Título e descrição não trazem número. O teaser diz "200+" e "Mais de 200": continua certo, nada a trocar.

## 3. Ordem
1. Primeiro envio; abrir os 4 endereços no Worker.
2. Rodapé de /travel-requirements, depois as 8 fichas. Publicar só o espelho.
3. Conferir no espelho: "213 países e territórios" no aviso; "Fichas por país e território (213)"; fichas `?pais=fk` (aviso de minas) e `?pais=sx` (entry.sx); claro e escuro; mapa da ficha em tela larga (ver o fim da segunda leitura).
4. Com o sim do Alberto, publicar no domínio.

## 4. Desfazer
Rodapés de volta para `burocracia-1.0.22.js` e publicar. Os arquivos novos podem ficar no Worker sem uso.

## 5. Se for preciso corrigir
- Antes de publicar: `python3 ferramentas/burocracia/territorios.py 2 <pasta Natural Earth>` (precisa de shapely; arquivos `50m_admin_0_countries.geojson` e `10m_admin_0_map_units.geojson`, sem o prefixo `ne_`).
- Depois de publicar: nunca regravar o 2 nem a 1.0.23; usar o número seguinte.

## 6. Reler primeiro
Curaçao (30 ou 90 dias), Cayman (autorização eletrônica em estudo), Gibraltar (acordo ainda provisório), taxa de embarque das Falkland (41 libras em 01/01/2027).
