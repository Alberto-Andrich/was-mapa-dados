#!/usr/bin/env python3
"""Gera paises.json, vacinas.json e divergencias.json. Uso: python3 gerar.py (sem rede)."""
import json, os
from fonte_cdc import C
import fonte_oms as OMS
from observacoes import O
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQUI + "/../../..")
HOJE = "2026-12-23"; LG = ("pt", "en", "es", "fr")
le = lambda p: json.load(open(os.path.join(RAIZ, p), encoding="utf-8"))
def grava(n, o): json.dump(o, open(f"{AQUI}/{n}", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
q = lambda t: dict(zip(LG, t)) if t else None
YB = "https://www.cdc.gov/yellow-book/hcp/"; INF = YB + "travel-associated-infections-diseases/"
F_CDC = {"nome": "CDC Yellow Book 2026, Yellow Fever Vaccine and Malaria Prevention Information, by Country", "url": YB + "preparing-international-travelers/yellow-fever-vaccine-and-malaria-prevention-information-by-country.html"}
F_OMS = {"nome": "OMS / WHO, International Travel and Health, Annex 1 (2022-11-18, rev. 2023-01-03)", "url": "https://cdn.who.int/media/docs/default-source/travel-and-health/countries-with-risk-of-yellow-fever-transmission.pdf"}
VAC = {"febre-amarela": ("Febre amarela","Yellow fever","Fiebre amarilla","Fièvre jaune"),
 "hep-a": ("Hepatite A","Hepatitis A","Hepatitis A","Hépatite A"), "hep-b": ("Hepatite B","Hepatitis B","Hepatitis B","Hépatite B"),
 "febre-tifoide": ("Febre tifoide","Typhoid","Fiebre tifoidea","Fièvre typhoïde"), "raiva": ("Raiva","Rabies","Rabia","Rage"),
 "encefalite-japonesa": ("Encefalite japonesa","Japanese encephalitis","Encefalitis japonesa","Encéphalite japonaise"),
 "encefalite-carrapato": ("Encefalite transmitida por carrapato","Tick-borne encephalitis","Encefalitis transmitida por garrapatas","Encéphalite à tiques"),
 "meningococica": ("Doença meningocócica","Meningococcal disease","Enfermedad meningocócica","Infection à méningocoque"),
 "sarampo": ("Sarampo","Measles","Sarampión","Rougeole"), "covid-19": ("Covid-19","COVID-19","COVID-19","Covid-19"),
 "rotina": ("Vacinas de rotina em dia","Routine vaccines up to date","Vacunas de rutina al día","Vaccins de routine à jour")}
# Vacinas citadas país a país nos capítulos da CDC (lista PARCIAL; ver LEIA.md)
JE = set("au bd bt bn mm kh cn in id jp la my np kp pg ph kr lk tw th tl vn".split())     # fora: ru, sg (não rotineira), pk (risco "unknown")
MEN = set("sn gm gn gw ml bf ci gh tg bj ng ne td cm sd ss er et sa".split())           # cinturão da meningite + peregrinos (sa)
TBE = set("at by be cn hr cz dk ee fi fr de hu it jp kz lv li lt mn nl no pl ru sk si se ch ua gb".split())  # fora: situação "unclear" e kr
CAP = {"encefalite-japonesa": (JE, "Japanese Encephalitis", "japanese-encephalitis"), "meningococica": (MEN, "Meningococcal Disease", "meningococcal-disease"),
       "encefalite-carrapato": (TBE, "Tick-Borne Encephalitis", "tick-borne-encephalitis")}
F_IL = {"nome": "CDC Travelers' Health, Israel, including the West Bank and Gaza", "url": "https://wwwnc.cdc.gov/travel/destinations/traveler/none/israel"}
COMPLETA = {"il": ["rotina","covid-19","hep-a","hep-b","sarampo","raiva"], "ps": ["rotina","covid-19","hep-a","hep-b","sarampo","raiva","febre-tifoide"]}
nomes = le("v1/alerta/paises.json")["p"]
NOME = {"hk": ("Hong Kong",)*4, "mo": ("Macau","Macao","Macao","Macao"), "ps": ("Palestina","Palestine","Palestina","Palestine"),
 "cd": ("República Democrática do Congo","Democratic Republic of the Congo","República Democrática del Congo","République démocratique du Congo"),
 "cg": ("República do Congo","Republic of the Congo","República del Congo","République du Congo")}
def menor(a, b):
    v = [x for x in (a, b) if x is not None]; return min(v) if v else None
idx = le("v1/burocracia/v2/indice.json")["p"]
saida, div = {}, []
for iso in sorted(set(idx) | set(C) | set(OMS.EXIGE)):
    c = C.get(iso); o = OMS.EXIGE.get(iso); fontes = []
    risco = None if iso == "ps" else ("parte" if iso in OMS.PARTE else iso in OMS.RISCO)
    if c:
        fontes.append(F_CDC); _, exige, idade, trans, mal, areas = c
        co = o or ("nao", None, None)
        if co != c[1:4] and iso != "gs":
            div.append({"iso": iso, "campo": "febre amarela", "cdc": c[1:4], "oms": co if o else "não consta na lista"})
        if o and exige == "de_risco":                       # regra: entre dois valores oficiais, o mais exigente
            idade, trans = menor(idade, o[1]), menor(trans, o[2])
    elif o: (exige, idade, trans), mal, areas = o, None, None   # só na OMS (wf)
    else: exige = idade = trans = mal = areas = None            # ps
    if iso in OMS.RISCO or o: fontes.append(F_OMS)
    parcial = ["febre-amarela"] if c and c[0] in ("tudo", "parte") else []
    for cod, (g, tit, slug) in CAP.items():
        if iso in g: parcial.append(cod); fontes.append({"nome": f"CDC Yellow Book 2026, {tit}", "url": INF + slug + ".html"})
    if iso in COMPLETA: fontes.append(F_IL)
    obs = None
    if iso in O:
        t, fs = O[iso]; obs = q(t)
        if fs == "BASE":
            x = next(v for v in le(f"v1/burocracia/v2/p/{iso}.json")["vac"] if v["id"] == "yellow-fever")["fonte"]; fs = [(x["name"], x["url"])]
        for n, u in fs:
            if u not in [f["url"] for f in fontes]: fontes.append({"nome": n, "url": u})
    saida[iso] = {"nome": q(NOME.get(iso) or nomes[iso]["n"]), "fa_risco": risco, "fa_exige": exige, "fa_idade": idade, "fa_transito_h": trans,
        "malaria": mal, "malaria_areas": q(areas), "vacinas": COMPLETA.get(iso), "vacinas_parcial": parcial, "obs": obs, "fontes": fontes, "conferido": HOJE}
grava("paises.json", saida); grava("vacinas.json", {k: q(v) for k, v in VAC.items()}); grava("divergencias.json", div)
print(len(saida), "registros;", len(div), "divergências CDC x OMS")
