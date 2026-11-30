# 2026-12-16 · Il sito di Propaganda Adv, prima e dopo

## Intestazione
| | |
|---|---|
| Data / ora | mercoledì 16/12/2026 · 18:30 `[BEST PRACTICE: validare con Insights]` |
| Piattaforme | Instagram + Facebook (cross-post) + TikTok `@propagandaadv0` |
| Pilastro · Funnel | Prima / Dopo · Fiducia → Conversione |
| Obiettivo | portare richieste di anteprima (DM con SITO) |
| Format | **F03 — Prima / Dopo** → `prompts/formati/F03_prima-dopo.md` |
| Livello CTA | **C** — «Ti piacerebbe vedere come starebbe il tuo? Anteprima gratuita: scrivi SITO» |
| Tempo di Giovanni | 5 min conferma · 15 min revisione |

> ⚠️ Il "dopo" è lo staging (`noindex`, in lavorazione): pubblicare solo se il nuovo sito è online o si dichiara "in arrivo". Il contenuto C è l'unico costruito sull'offerta.

## Checklist clip per Giovanni
**Nessuna clip da registrare.** Claude cattura il sito con `node prompts/formati/tools/capture_site.js https://propagandaadv.com/ out/2026-12-16_prima-dopo-propaganda/work/cap 14 1440 900` e anche il nuovo sito (staging) per il "dopo".
Giovanni conferma solo: consenso del cliente e URL.

## Blocco VARIABILI (già compilato)
```
CONTENUTO_SLUG:        2026-12-16_prima-dopo-propaganda
CARTELLA_CLIP:         ./clips/2026-12-16_prima-dopo-propaganda/
CARTELLA_OUTPUT:       ./out/2026-12-16_prima-dopo-propaganda/
PROGETTO / CLIENTE:    propagandaadv.com (prima) vs staging.propagandaadv.com (dopo)
SETTORE:               agenzia
URL_SITO:              https://propagandaadv.com/ → https://staging.propagandaadv.com/
HOOK_PRINCIPALE:       Il nostro sito faceva questo. Ora fa questo.
HOOK_ALTERNATIVI:      Abbiamo rifatto il nostro sito: ecco la differenza  |  Stessa agenzia. Sito completamente nuovo.
SEZIONI_DA_EVIDENZIARE: Cambiamenti da verificare nella cattura (es. struttura menu, gerarchia hero, call to action)
LIVELLO_CTA:           C
CTA_TESTO:             Ti piacerebbe vedere come starebbe il tuo? Anteprima gratuita: scrivi SITO
DATI_REALI:            nessun numero. I cambiamenti citati devono essere visibili nei frame.
HANDLE_FIRMA:          @propagandaadv____ (TikTok: @propagandaadv0)
LINK_BIO:              https://calendly.com/info-43026/presentazione-per-sito-web
AUDIO:                 nessuno nel file; si aggiunge in app
```

## Testi e struttura previsti
- Hook (0–2 s): Il nostro sito faceva questo. Ora fa questo.
- Etichette: PRIMA / DOPO
- Callout: 3 cambiamenti **visibili** (da verificare nei frame)
- End card: «Ti piacerebbe vedere come starebbe il tuo? Anteprima gratuita: scrivi SITO» · @propagandaadv____

## Istruzione di esecuzione
> Esegui il master prompt `prompts/formati/F03_prima-dopo.md` con queste variabili, usando la cattura automatica del sito (nessuna clip). Output in `out/2026-12-16_prima-dopo-propaganda/`.
> Rispetta i PRINCIPI NON NEGOZIABILI: nessun claim fuori da `DATI_REALI`, nessun dato personale a schermo, banner cookie su "Rifiuta".
> Mostra la preview e il report prima della consegna finale.

## Checklist di pubblicazione
- [ ] Rivedi `video_9x16.mp4`, `cover.jpg` e `cover_grid.jpg` (la griglia IG ritaglia al centro: l'hook deve restare leggibile).
- [ ] **Instagram:** carica il Reel, scegli la cover, caption (una delle 3), hashtag 5–8, testo alternativo; **cross-post su Facebook**.
- [ ] **TikTok:** carica lo stesso video, caption TikTok, 3–5 hashtag; usa i testi nativi se vuoi.
- [ ] Aggiungi **in app** l'audio di tendenza (genere indicato in `caption.md`), volume basso.
- [ ] Pubblica e **fissa il primo commento** (con SITO quando il livello CTA è B/C).
- [ ] Rispondi ai commenti e ai DM **nelle prime 2–3 ore** `[BEST PRACTICE]`.
- [ ] DM con SITO → script a 3 messaggi in `02_strategia/strategia.md` (§3.3); registra il lead in HubSpot con fonte Instagram/TikTok/Facebook.
- [ ] Segna `stato = pubblicato` in `03_calendario/calendario.csv`.
