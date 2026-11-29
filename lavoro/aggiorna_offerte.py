#!/usr/bin/env python3
"""Offerte di lavoro Optometria Giovane.

Ogni notte (GitHub Actions) cerca le offerte del settore ottico-optometrico
su Jooble e Adzuna, tiene solo quelle pertinenti, le classifica (ruolo,
regione, orario, stipendio, benefit, adatta a neodiplomati), collega i corsi
consigliati e scrive lavoro/offerte.json, letto dalla pagina Lavoro del sito.

Le chiavi NON sono nel codice: arrivano dai secrets del repository
(JOOBLE_API_KEY, ADZUNA_APP_ID, ADZUNA_APP_KEY).
"""
import datetime as dt
import hashlib
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

QUI = os.path.dirname(os.path.abspath(__file__))
USCITA = os.path.join(QUI, "offerte.json")
GIORNI_MAX = 45          # scarta annunci più vecchi
PAGINE = 3               # pagine per ricerca

# Ricerche: (parole chiave, paese, località)
RICERCHE = [(k, "it", "") for k in [
    "ottico", "ottico optometrista", "optometrista", "contattologo",
    "addetto vendita ottica", "tecnico di laboratorio ottico", "ottica occhiali",
]] + [(k, "ch", "Ticino") for k in ["ottico", "optometrista"]]

# Un annuncio è pertinente se il titolo contiene uno di questi...
PERTINENTE = re.compile(r"\b(ottic[oaie]|optometri[sc]t?[aie]?|optometria|contattolog[oaie]|occhial[ie]|lenti a contatto|lenti oftalmiche|ottica)\b", re.I)
# ...e nessuno di questi (falsi positivi frequenti)
ESCLUDI = re.compile(r"fibra|telecomunicaz|ottica industriale|cavi|networking|sistemi ottici|laser|ingegnere|fotonic|microscop|elettronic|semicondutt", re.I)

RUOLI = [  # (etichetta, regex sul testo) — il primo che corrisponde vince
    ("Optometrista", r"optometrist"),
    ("Contattologo", r"contattolog"),
    ("Tecnico di laboratorio", r"laboratori|montator|tecnico"),
    ("Direttore / responsabile negozio", r"direttor|responsabil|store manager|capo negozio|manager"),
    ("Addetto vendita", r"vendit|commess|sales|consulent"),
    ("Ottico", r"ottic"),
]

BENEFIT = [  # (etichetta, regex)
    ("Buoni pasto", r"buoni pasto|ticket restaurant|mensa"),
    ("Welfare aziendale", r"welfare"),
    ("Assicurazione sanitaria", r"assicurazione sanitaria|assistenza sanitaria|fondo sanitario"),
    ("Formazione pagata", r"formazione|corsi di aggiornamento|academy"),
    ("Provvigioni / bonus", r"provvigion|bonus|incentiv|premi di produzione"),
    ("Sconti dipendenti", r"sconto dipendent|sconti per i dipendenti|sconti dipendenti"),
    ("Auto aziendale", r"auto aziendale"),
    ("Alloggio", r"alloggio"),
]

NEODIPLOMATI = re.compile(r"neodiplomat|neolaureat|prima esperienza|senza esperienza|anche senza esperienza|junior|apprendist|tirocin|stage", re.I)
PART_TIME = re.compile(r"part[\s-]?time|tempo parziale", re.I)
FULL_TIME = re.compile(r"full[\s-]?time|tempo pieno", re.I)
SABATO = re.compile(r"sabato", re.I)
INDETERMINATO = re.compile(r"tempo indeterminato|indeterminato", re.I)
DETERMINATO = re.compile(r"tempo determinato|sostituzione maternit", re.I)

# Corsi consigliati: (regex sul testo dell'annuncio, nome corso)
CORSI = [
    (r"contattolog|lenti a contatto|\blac\b", "Lenti a contatto morbide"),
    (r"multifocal", "Lenti a contatto morbide multifocali"),
    (r"ortocheratolog|orto-?k", "Ortocheratologia"),
    (r"rgp|lenti rigide|gas permeabil", "Lenti a contatto RGP"),
    (r"optometrist|esame (della )?vista|esame visivo|refrazion|controllo della vista", "Anomalie della visione binoculare"),
    (r"progressiv|multifocali da vista|presbiop", "Lenti progressive"),
    (r"bambin|pediatric|miopia", "Optometria pediatrica"),
    (r"vendit|commess|consulen|sales|obiettivi di vendita", "Opto Sales Master"),
    (r"lampada a fessura|biomicroscop", "Lampada a fessura"),
    (r"topograf", "Topografia corneale"),
]
CORSO_NEODIPLOMATI = "Optometria & Lavoro"
UTM = "utm_source=sito&utm_medium=offerte_lavoro&utm_campaign=lavoro"


def link_corso(nome):
    q = urllib.parse.urlencode({"s": nome, "post_type": "product"})
    return f"https://optometriagiovane.it/?{q}&{UTM}"


# Capoluoghi e città principali -> regione (per i luoghi che arrivano come testo libero)
REGIONI = {
    "Abruzzo": "chieti l'aquila aquila pescara teramo",
    "Basilicata": "matera potenza",
    "Calabria": "catanzaro cosenza crotone reggio calabria vibo valentia",
    "Campania": "avellino benevento caserta napoli salerno",
    "Emilia-Romagna": "bologna ferrara forlì forli cesena modena parma piacenza ravenna reggio emilia rimini",
    "Friuli-Venezia Giulia": "gorizia pordenone trieste udine",
    "Lazio": "frosinone latina rieti roma viterbo",
    "Liguria": "genova imperia la spezia savona",
    "Lombardia": "bergamo brescia como cremona lecco lodi mantova milano monza pavia sondrio varese busto arsizio gallarate legnano saronno sesto san giovanni",
    "Marche": "ancona ascoli piceno fermo macerata pesaro urbino",
    "Molise": "campobasso isernia",
    "Piemonte": "alessandria asti biella cuneo novara torino verbania vercelli",
    "Puglia": "bari barletta andria trani brindisi foggia lecce taranto",
    "Sardegna": "cagliari nuoro oristano sassari olbia",
    "Sicilia": "agrigento caltanissetta catania enna messina palermo ragusa siracusa trapani",
    "Toscana": "arezzo firenze grosseto livorno lucca massa carrara pisa pistoia prato siena",
    "Trentino-Alto Adige": "bolzano trento",
    "Umbria": "perugia terni",
    "Valle d'Aosta": "aosta",
    "Veneto": "belluno padova rovigo treviso venezia mestre verona vicenza",
    "Ticino (CH)": "lugano bellinzona locarno mendrisio chiasso ticino",
}


def regione_da_testo(testo):
    t = (testo or "").lower()
    for reg in REGIONI:
        if reg.lower().split(" (")[0] in t:
            return reg
    for reg, citta in REGIONI.items():
        for c in sorted(citta.split(" "), key=len, reverse=True):
            if len(c) > 3 and re.search(rf"\b{re.escape(c)}\b", t):
                return reg
    return ""


def http(url, data=None, tentativi=3):
    for i in range(tentativi):
        try:
            req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", "User-Agent": "OptometriaGiovane-Lavoro/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # noqa: BLE001
            print(f"  errore ({i + 1}/{tentativi}): {e}", file=sys.stderr)
            time.sleep(3 * (i + 1))
    return None


def pulisci(html):
    t = re.sub(r"<[^>]+>", " ", html or "")
    t = re.sub(r"&nbsp;|&#160;", " ", t)
    t = re.sub(r"&amp;", "&", t)
    return re.sub(r"\s+", " ", t).strip()


def da_jooble(chiave, parole, paese, luogo):
    host = "it.jooble.org" if paese == "it" else "ch.jooble.org"
    out = []
    for p in range(1, PAGINE + 1):
        body = json.dumps({"keywords": parole, "location": luogo, "page": str(p)}).encode()
        r = http(f"https://{host}/api/{chiave}", data=body)
        jobs = (r or {}).get("jobs") or []
        for j in jobs:
            out.append({
                "fonte": "Jooble", "paese": paese,
                "titolo": j.get("title", ""), "azienda": j.get("company", ""),
                "luogo": j.get("location", ""), "regione_api": "",
                "testo": pulisci(j.get("snippet", "")),
                "stipendio_testo": pulisci(j.get("salary", "")), "stipendio_min": None, "stipendio_max": None,
                "contratto_api": j.get("type", ""), "link": j.get("link", ""),
                "data": (j.get("updated") or "")[:10],
            })
        if len(jobs) < 20:
            break
        time.sleep(1)
    return out


def da_adzuna(app_id, app_key, parole, paese, luogo):
    out = []
    for p in range(1, PAGINE + 1):
        q = {"app_id": app_id, "app_key": app_key, "what": parole, "results_per_page": 50, "max_days_old": GIORNI_MAX, "content-type": "application/json"}
        if luogo:
            q["where"] = luogo
        r = http(f"https://api.adzuna.com/v1/api/jobs/{paese}/search/{p}?" + urllib.parse.urlencode(q))
        res = (r or {}).get("results") or []
        for j in res:
            area = (j.get("location") or {}).get("area") or []
            stima = j.get("salary_is_predicted") in (1, "1")
            out.append({
                "fonte": "Adzuna", "paese": paese,
                "titolo": pulisci(j.get("title", "")), "azienda": (j.get("company") or {}).get("display_name", ""),
                "luogo": (j.get("location") or {}).get("display_name", ""),
                "regione_api": area[1] if len(area) > 1 else "",
                "testo": pulisci(j.get("description", "")),
                "stipendio_testo": "", "stipendio_min": None if stima else j.get("salary_min"),
                "stipendio_max": None if stima else j.get("salary_max"),
                "contratto_api": " ".join(x for x in [j.get("contract_time") or "", j.get("contract_type") or ""] if x),
                "link": j.get("redirect_url", ""), "data": (j.get("created") or "")[:10],
            })
        if len(res) < 50:
            break
        time.sleep(1)
    return out


def numeri_stipendio(testo):
    """Estrae min/max da testi tipo '1.400 € - 1.800 € al mese' o '25.000 € annui'."""
    if not testo:
        return None, None
    nums = [float(n.replace(".", "").replace(",", ".")) for n in re.findall(r"\d{1,3}(?:[.\s]\d{3})+(?:,\d+)?|\d{3,6}(?:,\d+)?", testo)]
    nums = [n for n in nums if n >= 500]
    if not nums:
        return None, None
    return min(nums), max(nums)


def mensile(v):
    """Porta a € lordi mensili indicativi (annuo / 13 se il valore è annuale)."""
    if v is None:
        return None
    return round(v / 13) if v > 6000 else round(v)


def classifica(o):
    tutto = f"{o['titolo']} {o['testo']} {o['contratto_api']}"
    ruolo = next((et for et, rx in RUOLI if re.search(rx, o["titolo"], re.I)), None) \
        or next((et for et, rx in RUOLI if re.search(rx, tutto, re.I)), "Ottico")
    if PART_TIME.search(tutto) or "part_time" in o["contratto_api"]:
        orario = "Part time"
    elif FULL_TIME.search(tutto) or "full_time" in o["contratto_api"]:
        orario = "Tempo pieno"
    else:
        orario = "Non indicato"
    if INDETERMINATO.search(tutto) or "permanent" in o["contratto_api"]:
        contratto = "Indeterminato"
    elif DETERMINATO.search(tutto) or "contract" in o["contratto_api"]:
        contratto = "Determinato"
    else:
        contratto = "Non indicato"
    smin, smax = o["stipendio_min"], o["stipendio_max"]
    if smin is None and smax is None:
        smin, smax = numeri_stipendio(o["stipendio_testo"])
    smin, smax = mensile(smin), mensile(smax)
    neo = bool(NEODIPLOMATI.search(tutto))
    corsi = []
    for rx, nome in CORSI:
        if re.search(rx, tutto, re.I) and nome not in corsi:
            corsi.append(nome)
    if neo:
        corsi.insert(0, CORSO_NEODIPLOMATI)
    if not corsi:
        corsi = [CORSO_NEODIPLOMATI if ruolo in ("Ottico", "Addetto vendita") else "Anomalie della visione binoculare"]
    corsi = corsi[:2]
    regione = o["regione_api"] if o["paese"] == "it" and o["regione_api"] else regione_da_testo(f"{o['luogo']} {o['regione_api']}")
    if o["paese"] == "ch":
        regione = "Ticino (CH)"
    chiave = re.sub(r"\W+", "", f"{o['titolo']}{o['azienda']}{o['luogo']}".lower())
    return {
        "id": hashlib.sha1(chiave.encode()).hexdigest()[:12],
        "titolo": o["titolo"], "azienda": o["azienda"] or "Azienda riservata",
        "luogo": o["luogo"], "regione": regione or "Altro", "paese": "Svizzera" if o["paese"] == "ch" else "Italia",
        "ruolo": ruolo, "orario": orario, "contratto": contratto, "sabato": bool(SABATO.search(tutto)),
        "stipendio_min": smin, "stipendio_max": smax,
        "valuta": "CHF" if o["paese"] == "ch" else "€",
        "benefit": [et for et, rx in BENEFIT if re.search(rx, tutto, re.I)],
        "neodiplomati": neo,
        "riassunto": (o["testo"][:220] + "…") if len(o["testo"]) > 220 else o["testo"],
        "corsi": [{"nome": c, "link": link_corso(c)} for c in corsi],
        "fonte": o["fonte"], "link": o["link"], "data": o["data"],
    }


def main():
    jk = os.environ.get("JOOBLE_API_KEY", "").strip()
    aid = os.environ.get("ADZUNA_APP_ID", "").strip()
    akey = os.environ.get("ADZUNA_APP_KEY", "").strip()
    if not (jk or (aid and akey)):
        sys.exit("Mancano le chiavi: imposta i secrets JOOBLE_API_KEY e/o ADZUNA_APP_ID + ADZUNA_APP_KEY.")
    grezze = []
    for parole, paese, luogo in RICERCHE:
        if jk:
            print(f"Jooble {paese} · {parole}")
            grezze += da_jooble(jk, parole, paese, luogo)
        if aid and akey:
            print(f"Adzuna {paese} · {parole}")
            grezze += da_adzuna(aid, akey, parole, paese, luogo)
    limite = (dt.date.today() - dt.timedelta(days=GIORNI_MAX)).isoformat()
    offerte, visti = [], set()
    for o in grezze:
        if not o["link"] or not PERTINENTE.search(o["titolo"]) or ESCLUDI.search(f"{o['titolo']} {o['testo']}"):
            continue
        if o["data"] and o["data"] < limite:
            continue
        c = classifica(o)
        if c["id"] in visti:
            continue
        visti.add(c["id"])
        offerte.append(c)
    offerte.sort(key=lambda x: x["data"] or "", reverse=True)
    dati = {
        "aggiornato": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "totale": len(offerte),
        "regioni": sorted({o["regione"] for o in offerte}),
        "ruoli": sorted({o["ruolo"] for o in offerte}),
        "benefit": sorted({b for o in offerte for b in o["benefit"]}),
        "offerte": offerte,
    }
    if not offerte and os.path.exists(USCITA):
        sys.exit("Nessuna offerta trovata: tengo il file precedente (probabile errore delle API).")
    with open(USCITA, "w", encoding="utf-8") as f:
        json.dump(dati, f, ensure_ascii=False, indent=1)
    print(f"Scritte {len(offerte)} offerte su {len(grezze)} risultati grezzi.")


if __name__ == "__main__":
    main()
