# Reel del mercoledì – caso studio clinico (dal 02/12/2026)

Il mercoledì non è più un carosello: è un **REEL** su un caso studio clinico.
Riferimento approvato da Andrea: reel "Ipermetropia latente" del 02/12/2026 (v6, 1:06).

## File di riferimento in questa cartella
- `reel-dinamico.py` – motore del montaggio (scene, animazioni, sottotitoli parola per parola).
- `esempio-mercoledi.json` – storia del reel di riferimento (scene, testi, B-roll, tempi).
- `esempio-mercoledi-parole.json` – parole della voce con i tempi (formato dei sottotitoli).
- `esempio-mercoledi-voce.py` – esempio di come si monta la traccia voce dai pezzi e si calcolano i tempi.
- `copertina-mercoledi.html` – modello della copertina 1080x1920.

## Struttura del reel (60–70 secondi)
1. **Gancio (circa 5 s)**: contraddizione + promessa, es. "Dieci decimi naturali... eppure è ipermetrope. Ecco i cinque test per scoprirlo."
   Scena `gancio` con righe a tempo (`at` = secondo in cui la voce dice la parola), parola chiave in `rosso`, "5 test per scoprirlo" in `evid`, animazione sotto, `no_glitch`, `ogni` 3.5 (pochi cambi di B-roll).
2. **Test 1/5 … 5/5**: scene `passo` con pill "TEST k/5", numero grande, titolo, sottotitolo breve e un'animazione clinica (autorefrattometro, cover_test, schiascopia, scala, bilancia, occhio_ipermetrope…). Valori di esempio coerenti.
3. **Grafico** con i valori a confronto (`fonte_testo`: "Valori di esempio").
4. **La soluzione** (`frase`, pill "LA SOLUZIONE").
5. **Quando inviare all'oculista** (`lista`, fondo azzurro).
6. **Chiusura** (`fine`): domanda per i commenti, es. "Tu che test faresti?" / "Ti è mai capitato? Scrivilo nei commenti", pulsanti "COMMENTA il tuo caso" e "MANDALO al collega", corso più coerente. NON "Scrivi CASO e ti mando la scheda in DM".

## Voce (ElevenLabs)
- Voce clonata "Voce Andrea", voice_id `avVjMIlTkYzsp2HNKb7q`, **modello `eleven_v4`** (mai `eleven_multilingual_v2`: suona robotico), 1 sola generazione.
- Testo parlato, da collega a collega ("Allora…", "ti fermi", "ricontrolli"); pause con "..." e a capo, niente tag `<break>`.
- Grafie per la pronuncia: schiascopìa, cicloplegìa, fògghing (fogging all'inglese), emmetropìa (evitare "emmetrope": la voce sbaglia l'accento).
- Dopo la generazione: trascrizione con `eleven_scribe_v1` (connect_from = nodo della voce) per avere i tempi di ogni parola.
- Montaggio voce: pause interne max 0,15 s, 0,1 s tra le scene, poi `atempo=1.08` (leggermente più veloce). I tempi delle parole vanno divisi per 1.08.
- Sottotitoli: file JSON di parole (`text`, `start`, `end`) passato in `"sottotitoli"`; nel testo dei sottotitoli usare la grafia normale (schiascopia, fogging, cicloplegia).

## Montaggio
- `python3 reel-dinamico.py storia.json uscita.mp4` (B-roll, loghi, `ph-end.webp`, `musica.mp3`, voce e parole nella stessa cartella della storia).
- Musica Light Minimal Background (gudsounds) sotto la voce, effetti sonori morbidi.
- Niente lampi bianchi, pochi cambi di B-roll nei primi secondi.
- Controllare i fotogrammi: nessun testo sovrapposto o fuori dai bordi, sottotitoli che non escono dallo schermo.

## Pacchetto da consegnare
Reel MP4 1080x1920, copertina PNG 1080x1920 (modello `copertina-mercoledi.html`), testo del post molto dettagliato
(gancio, tutti i test con i valori di esempio e la spiegazione, soluzione, quando inviare all'oculista, domanda finale, hashtag),
articolo per il blog nel Doc.

## Regole cliniche di Andrea
- Senza cicloplegia l'autorefrattometro può indurre uno shift miopico.
- Esoforia da vicino: l'accomodazione sta influenzando le vergenze (non "accomodazione in tensione").
- Soggettivo: non fermarsi ai 10/10, proseguire fino alla massima acuità visiva con la lente più positiva.
- Restare nelle competenze dell'optometrista; cristallino sempre "opacizzato".
