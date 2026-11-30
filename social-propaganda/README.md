# Piano editoriale social — Propaganda Adv (design e siti)

Fonte editoriale: **staging.propagandaadv.com** · Reference: @ayzz.thedesigner (analisi in `01_analisi/`).
Stato: **piano approvato da Giovanni (30/11/2026).** Task create su ClickUp nella lista "Piano Editoriale Social — Dicembre 2026" (7 uscite con 3 sottotask ciascuna + 4 revisioni del lunedì).
Calendario operativo (cosa fornire, scadenze, prompt da copiare): `03_calendario/calendario_operativo.html`.

## Struttura
```
01_analisi/     reference (griglia, views, insight), audit profili, fonti del sito
02_strategia/   posizionamento, pilastri, funnel, DM
03_calendario/  calendario.csv e calendario.md (7 uscite, 2 dic – 23 dic 2026)
prompts/formati/    F01 Showcase · F02 Volto+sito · F03 Prima/Dopo · F04 Metodo  (+ tools/capture_site.js)
prompts/contenuti/  un prompt pronto per ogni uscita
clips/          le clip di Giovanni, una cartella per uscita
out/            i video montati
```

## Come produrre un contenuto
1. **Carica le clip** in `clips/<data>_<slug>/` (o niente, se il contenuto è a cattura automatica).
2. Scrivi a Claude Code: *«Esegui prompts/contenuti/<file>.md»*.
3. **Controlla** preview, cover, caption e report QA in `out/<data>_<slug>/`.
4. **Pubblica** seguendo la checklist in fondo al prompt (IG + FB + TikTok, audio in app, primo commento).

## Come rigenerare il calendario per le 4 settimane successive
1. A fine mese raccogli dagli Insights, per ogni contenuto: reach, % di visione completa, condivisioni, salvataggi, nuovi follower; e i DM con SITO.
2. Calcola la **mediana** delle condivisioni+salvataggi sui tuoi contenuti.
3. **Replica** i format sopra la mediana (nuovo progetto, stesso format); **sostituisci** quelli sotto; ritocca solo l'hook prima di abbandonare un format.
4. Mantieni **almeno 1 contenuto con CTA B o C a settimana**, C ≈ 30%.
5. Aggiorna `03_calendario/calendario.csv` (colonna `stato`) e chiedi a Claude Code di rigenerare calendario e prompt.

## KPI
- **Visibilità:** reach, % di visione completa, condivisioni, salvataggi.
- **Business:** DM con parola chiave SITO, call prenotate da "Presentazione per Sito Web", anteprime consegnate, preventivi.
- I benchmark si costruiscono sui **dati propri** dopo le prime 3–4 settimane: ogni numero esterno è solo un punto di partenza `[BEST PRACTICE]`.
