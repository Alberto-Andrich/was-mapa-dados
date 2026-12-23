#!/usr/bin/env python3
"""Valida paises.json e vacinas.json. Sai com erro se algo fugir do esquema."""
import json, os, re, sys, collections
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../../..")
P = json.load(open(A + "/paises.json")); V = json.load(open(A + "/vacinas.json")); I = json.load(open(R + "/v1/burocracia/v2/indice.json"))["p"]
E = []; LG = {"pt", "en", "es", "fr"}; nul = collections.Counter(); nul_idx = collections.Counter()
CH = ["nome","fa_risco","fa_exige","fa_idade","fa_transito_h","malaria","malaria_areas","vacinas","vacinas_parcial","obs","fontes","conferido"]
PROIB = re.compile(r"atovaqu|proguanil|doxi|doxy|mefloqu|cloroqu|chloroqu|primaqu|tafenoqu|quimioprof|chemoproph|chimioproph|\bmg\b|\bdos[ei]s?\b|comprimid|tablet|booster|refor[cç]o", re.I)
E += [f"falta {k}" for k in I if k not in P]
def l4(k, c, x):
    if set(x) != LG or not all(isinstance(t, str) and t.strip() for t in x.values()): E.append(f"{k}.{c}: línguas")
    for t in x.values():
        if PROIB.search(t): E.append(f"{k}.{c}: termo proibido: {t}")
for k, d in P.items():
    if not re.fullmatch("[a-z]{2}", k) or list(d) != CH: E.append(f"{k}: chaves")
    for c in CH:
        if d[c] is None: nul[c] += 1; nul_idx[c] += k in I
    l4(k, "nome", d["nome"])
    for c in ("malaria_areas", "obs"):
        if d[c]: l4(k, c, d[c])
    if d["obs"] and any(len(re.findall(r"[.!?](?:\s|$)", t)) != 1 for t in d["obs"].values()): E.append(f"{k}.obs: mais de uma frase")
    if d["fa_risco"] not in (True, False, "parte", None): E.append(f"{k}.fa_risco")
    if d["fa_exige"] not in ("todos", "de_risco", "nao", None): E.append(f"{k}.fa_exige")
    if d["fa_idade"] not in (6, 9, 12, None) or d["fa_transito_h"] not in (0, 4, 12, 24, None): E.append(f"{k}: idade/trânsito")
    if d["fa_exige"] in ("nao", None) and (d["fa_idade"], d["fa_transito_h"]) != (None, None): E.append(f"{k}: idade sem exigência")
    if d["malaria"] not in ("sim", "parte", "nao", None): E.append(f"{k}.malaria")
    if d["malaria"] in ("sim", "parte") and not d["malaria_areas"]: E.append(f"{k}: malária sem área")
    if any(x not in V for x in (d["vacinas"] or []) + d["vacinas_parcial"]): E.append(f"{k}.vacinas")
    if not d["fontes"] or any(not f["url"].startswith("https://") or not f["nome"] for f in d["fontes"]): E.append(f"{k}.fontes")
for k, x in V.items(): l4("vacinas", k, x)
print("registros", len(P), "| países do índice", len(I), "| territórios extras", len(P) - len(I))
print("null (todos)", dict(nul)); print("null (só índice)", dict(nul_idx))
for c in ("fa_risco", "fa_exige", "malaria"): print(c, dict(collections.Counter(str(P[k][c]) for k in I)))
print("com obs", sum(bool(d["obs"]) for d in P.values()), "| vacinas_parcial não vazia (índice)", sum(bool(P[k]["vacinas_parcial"]) for k in I))
print("ERROS", E or "nenhum"); sys.exit(bool(E))
