# Pacchetto del mercoledì – Optometria Giovane (Andrea Astarita)

ATTENZIONE (01/12/2026): dal piano del 29/11 il mercoledì è sempre un CASO STUDIO clinico e i miti sono passati al sabato. La rotazione qui sotto è sospesa finché Andrea non conferma come procedere.

Ogni martedì sera prepara il pacchetto per il mercoledì mattina. Rispondi in italiano.
Pubblico: 100% Ottici Optometristi italiani. Autore sempre "Andrea Astarita", sotto il nome "Optometrista".

## Rotazione (settimane dal 25/11/2026, modulo 3)
- 0 → ERRORI · stile A (body class="A"; slide k/w alternate, checklist k, invito a) · etichetta "✕ ERRORI"
- 1 → FALSI MITI · stile B (body class="B"; slide cr, invito ink; righe `<div class="rule t"></div><div class="rule b"></div>` in ogni slide) · etichetta "FALSO MITO · N° xx"; nei box usa "IL MITO" / "LA REALTÀ"
- 2 → NOVITÀ DAL SETTORE · stile C (body class="C"; copertina a, interne lt, invito a; logo-white sulle a) · etichetta "✦ NOVITÀ"
Esempi: 2/12 Miti, 9/12 Novità, 16/12 Errori, 23/12 Miti…

## Scelta del tema
- Controlla `storico.md` e non ripetere temi. Varia le aree (binoculare, refrazione, lenti oftalmiche, LAC, miopia, pediatria, occhio secco, lampada a fessura, chirurgia refrattiva/cataratta, ipovisione).
- NOVITÀ: cerca con WebSearch notizie delle ultime 2–4 settimane (studi, prodotti, normative, eventi del settore ottico-optometrico, anche italiani), apri le fonti con WebFetch, cita le fonti nell'articolo e in una piccola riga `.src` sull'ultima slide di contenuto. Mai inventare dati.
- Contenuti clinicamente corretti e prudenti; niente statistiche senza fonte.
- Collega la CTA a un corso/webinar pertinente di Optometria Giovane, lasciando il link come [link al corso …].

## Output (stessa struttura del 25/11)
1. Un Doc (Docs type, tool Claude Docs) intitolato "Mercoledì GG/MM · <Rubrica>: <tema>", byline data · Andrea Astarita · Optometria Giovane, 2 sezioni (dal 24/11 niente newsletter: esce lun e gio):
   - Articolo per il blog (titolo SEO, meta description, slug, articolo ~800–1100 parole con H3, firma)
   - Didascalia Instagram in blocco ```text (domanda d'apertura, elenco, CTA salva/condividi, 6–8 hashtag di nicchia)
2. Carosello 7 slide 1080x1350: crea cartella `AAAA-MM-GG-<tema>/slides.html` (vedi `2026-11-25-cover-test/slides.html` per la struttura dei blocchi; CSS in `mercoledi.css`, asset in `assets/`), poi `python3 render.py <cartella>`; controlla l'anteprima con Read (niente testi tagliati, niente overflow) e invia con SendUserFile anteprima PNG + ZIP rinominato `Carosello-<gg><mese>-<rubrica>-<tema>.zip`.
   Struttura: 1 copertina (tag, h1 con <em>, sottotitolo, autore con foto + "Optometrista") · 2 il problema/contesto · 3–5 i tre punti · 6 checklist "da salvare" · 7 invito (domanda .big, 2 righe .cta, autore con foto + "@optometria_giovane").
   Testi brevi: h1 ≤ 12 parole, box ≤ 2 righe.
3. Aggiungi una riga a `storico.md` (data, rubrica, tema).
4. Messaggio finale breve con SendUserMessage: rubrica e tema, link al Doc, cosa sostituire ([link…]).
5. Programma il prossimo martedì con send_later (stesso messaggio, martedì successivo ore 20:00 Europe/Zurich).
