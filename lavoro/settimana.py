#!/usr/bin/env python3
"""I 5 annunci della settimana per le storie Instagram di Optometria Giovane.

Ogni martedì (GitHub Actions) legge dal sito:
  - gli annunci pubblicati dai centri ottici (WP Job Manager, /wp-json/wp/v2/job-listings)
  - gli annunci di Careerjet tramite /wp-json/og/v1/jobs (la chiave resta sul sito)
tiene solo quelli del settore, li ordina per stipendio e rilevanza e scrive
lavoro/settimana.json, che l'attività del martedì usa per creare le storie.
"""
import datetime as dt
import email.utils
import html
import json
import os
import re
import time
import urllib.parse
import urllib.request

SITO = "https://www.optometriagiovane.it"
QUI = os.path.dirname(os.path.abspath(__file__))
USCITA = os.path.join(QUI, "settimana.json")
UA = "Mozilla/5.0 (compatible; OptometriaGiovane-settimana/1.0; +https://www.optometriagiovane.it/lavoro/)"

RUOLI = ["ottico", "optometrista", "contattologo", "addetto vendita ottica"]
ORDINI = ["salary", "date"]
PAGINE = 2

REL = re.compile(r"ottic[oaih]|optometr|contattolog|occhial|lenti|oftalm|centro ottico", re.I)
FUORI = re.compile(r"lettore ottic|fibra ottic|cavi ottic|inventari|magazzin|ottica di rete|sensori ottic|ingegner|fotonic|laser|fisico medico|radioterap|tracking|gating|ottica industriale", re.I)
SETTORE = re.compile(r"centro ottico|settore ottic|negozi? di ottica|ottica e optometria|punto vendita ottic", re.I)
CORE = re.compile(r"ottic[oaih]|optometr|contattolog", re.I)
DOM = re.compile(r"no domenic|domenica libera|domeniche libere|chius[oi] la domenica|negozi? su strada", re.I)
WEL = re.compile(r"buoni pasto|ticket|welfare|mensa", re.I)
PRI = re.compile(r"prima esperienza|neo ?abilitat|neodiplomat|junior|anche senza esperienza|apprendist", re.I)
PT = re.compile(r"part[\s-]?time|tempo parziale", re.I)
IND = re.compile(r"indeterminato", re.I)

CORSI = [
    (re.compile(r"ortocheratolog", re.I), "Avanzato | Ortocheratologia"),
    (re.compile(r"contattolog|lenti a contatto|\blac\b", re.I), "Base | Lenti a contatto Morbide"),
    (re.compile(r"progressiv|multifocal", re.I), "Masterclass | Lenti progressive"),
    (re.compile(r"vendit|commess|sales|addetto|store manager|responsabile|direttore", re.I), "Masterclass | Opto Sales Master"),
    (re.compile(r"neodiplomat|neolaureat|prima esperienza|junior|apprendist|stage|tirocin", re.I), "Base | Optometria & Lavoro"),
    (re.compile(r"optometrist|esame visivo|refrazion", re.I), "Masterclass Esame Visivo"),
    (re.compile(r"ottic", re.I), "Base | Optometria & Lavoro"),
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def mensile(j):
    v = j.get("smin") or 0
    if j.get("smax"):
        v = (v + j["smax"]) / 2 if v else j["smax"]
    t = j.get("stype") or ""
    return round({"Y": v / 13, "M": v, "W": v * 4.33, "D": v * 21, "H": v * 160}.get(t, 0))


def eur(n):
    return f"{int(round(n)):,}".replace(",", ".")


def stipendio(j):
    if not j.get("smin") and not j.get("smax"):
        return ""
    u = {"Y": "anno", "M": "mese", "W": "settimana", "D": "giorno", "H": "ora"}.get(j.get("stype"), "")
    a, b = j.get("smin") or j.get("smax"), j.get("smax") or 0
    s = "€ " + eur(a) + (" – " + eur(b) if b and b > a else "")
    return s + (" / " + u if u else "")


def data(s):
    try:
        return email.utils.parsedate_to_datetime(s).astimezone(dt.timezone.utc)
    except Exception:
        return None


def corso(t, titolo=""):
    for rx, nome in CORSI:
        if titolo and rx.search(titolo):
            return nome
    for rx, nome in CORSI:
        if rx.search(t):
            return nome
    return "Base | Optometria & Lavoro"


def etichette(t, j):
    e = []
    s = stipendio(j)
    if s:
        e.append(s)
    if IND.search(t):
        e.append("Tempo indeterminato")
    if PT.search(t):
        e.append("Part-time")
    if DOM.search(t):
        e.append("No domeniche")
    if WEL.search(t):
        e.append("Buoni pasto / welfare")
    if PRI.search(t):
        e.append("Prima esperienza")
    return e[:4]


def careerjet():
    out = []
    for q in RUOLI:
        for so in ORDINI:
            for p in range(1, PAGINE + 1):
                url = SITO + "/wp-json/og/v1/jobs?" + urllib.parse.urlencode({"q": q, "sort": so, "p": p})
                try:
                    d = get(url)
                except Exception as e:  # noqa: BLE001
                    print("errore", url, e)
                    continue
                out += d.get("jobs") or []
                time.sleep(1.5)
    return out


def centri_ottici():
    try:
        d = get(SITO + "/wp-json/wp/v2/job-listings?per_page=20&_fields=title,link,date_gmt,meta,content")
    except Exception as e:  # noqa: BLE001
        print("errore annunci centri ottici", e)
        return []
    res = []
    for p in d:
        m = p.get("meta") or {}
        testo = html.unescape(re.sub("<[^>]+>", " ", (p.get("content") or {}).get("rendered", "")))
        res.append({
            "title": html.unescape((p.get("title") or {}).get("rendered", "")),
            "company": m.get("_company_name") or "",
            "locations": m.get("_job_location") or "",
            "date": p.get("date_gmt", "") + "Z",
            "desc": re.sub(r"\s+", " ", testo).strip()[:300],
            "url": p.get("link", ""),
            "smin": float(m.get("_job_salary") or 0) if str(m.get("_job_salary") or "").replace(".", "").isdigit() else 0,
            "smax": 0,
            "stype": {"MONTH": "M", "YEAR": "Y", "HOUR": "H", "WEEK": "W", "DAY": "D"}.get(str(m.get("_job_salary_unit") or "MONTH"), "M"),
            "fonte": "centro ottico",
        })
    return res


def in_attesa():
    """Numero di annunci dei centri ottici in attesa di approvazione (solo il conteggio)."""
    try:
        d = get(SITO + "/wp-json/og/v1/annunci-in-attesa")
        return int(d.get("in_attesa", 0)), d.get("piu_vecchio") or ""
    except Exception as e:  # noqa: BLE001
        print("conteggio annunci in attesa non disponibile", e)
        return None, ""


def main():
    ora = dt.datetime.now(dt.timezone.utc)
    attesa, attesa_dal = in_attesa()
    visti, cand = set(), []
    for j in centri_ottici() + careerjet():
        t = f"{j.get('title', '')} {j.get('desc', '')}"
        if FUORI.search(t):
            continue
        if not (REL.search(j.get("title", "")) or SETTORE.search(t)):
            continue
        k = (j.get("title", "").lower().strip(), j.get("company", "").lower().strip(), j.get("locations", "").lower().strip())
        if k in visti:
            continue
        visti.add(k)
        d = data(j.get("date", "")) if "," in j.get("date", "") else None
        if d is None and j.get("date"):
            try:
                d = dt.datetime.fromisoformat(j["date"].replace("Z", "+00:00"))
            except Exception:
                d = None
        j["_giorni"] = (ora - d).days if d else 99
        j["_mese"] = mensile(j)
        cand.append(j)

    def punteggio(j):
        t = f"{j.get('title', '')} {j.get('desc', '')}"
        s = min(j["_mese"], 3000) / 3000 * 60
        s += 15 if CORE.search(j.get("title", "")) else 0
        s += 25 if j.get("fonte") == "centro ottico" else 0
        s += 4 * sum(bool(rx.search(t)) for rx in (DOM, WEL, PRI, IND))
        s -= j["_giorni"] * 1.5
        return s

    scelti = []
    for finestra in (7, 14, 30):
        pool = sorted([j for j in cand if j["_giorni"] <= finestra], key=punteggio, reverse=True)
        scelti, aziende, citta = [], set(), {}
        for j in pool:
            az = j.get("company", "").lower()
            ci = j.get("locations", "").lower()
            if az and az in aziende:
                continue
            if citta.get(ci, 0) >= 2:
                continue
            scelti.append(j)
            aziende.add(az)
            citta[ci] = citta.get(ci, 0) + 1
            if len(scelti) == 5:
                break
        if len(scelti) == 5:
            break

    risultato = {
        "generato": ora.isoformat(timespec="seconds"),
        "candidati": len(cand),
        "in_attesa_di_approvazione": attesa,
        "in_attesa_dal": attesa_dal,
        "annunci": [{
            "titolo": re.sub(r"\s+", " ", j.get("title", "")).strip(),
            "azienda": j.get("company", ""),
            "citta": j.get("locations", ""),
            "giorni_fa": j["_giorni"],
            "stipendio_mensile_stimato": j["_mese"],
            "etichette": etichette(f"{j.get('title', '')} {j.get('desc', '')}", j),
            "corso": corso(f"{j.get('title', '')} {j.get('desc', '')}", j.get("title", "")),
            "descrizione": j.get("desc", "")[:300],
            "fonte": j.get("fonte", "Careerjet"),
            "url": j.get("url", ""),
        } for j in scelti],
    }
    with open(USCITA, "w", encoding="utf-8") as f:
        json.dump(risultato, f, ensure_ascii=False, indent=1)
    print(f"{len(cand)} candidati, scelti {len(scelti)}")


if __name__ == "__main__":
    main()
