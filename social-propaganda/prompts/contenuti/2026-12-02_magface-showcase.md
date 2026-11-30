# 2026-12-02 · Magface — la tecnologia spiegata dal sito

## Intestazione
| | |
|---|---|
| Data / ora | mercoledì 02/12/2026 · 18:30 `[BEST PRACTICE: validare con Insights]` |
| Piattaforme | Instagram + Facebook (cross-post) + TikTok `@propagandaadv0` |
| Pilastro · Funnel | Siti realizzati · Scoperta |
| Obiettivo | far conoscere il lavoro (reach, condivisioni) |
| Format | **F01 — Website Showcase** → `prompts/formati/F01_website-showcase.md` |
| Livello CTA | **B** — «Vuoi l'anteprima del tuo nuovo sito? Scrivi SITO» |
| Tempo di Giovanni | 0 min riprese · 10 min revisione |

> **Contenuto di partenza: può uscire mercoledì 2 dicembre senza che Giovanni registri nulla.** La cattura è già stata provata: l'hero ("Superfici che si sostituiscono. Non si demoliscono.") è forte e il banner cookie si chiude con "Rifiuta".

## Checklist clip per Giovanni
**Nessuna clip da registrare.** Claude cattura il sito con `node prompts/formati/tools/capture_site.js https://www.magface.it/ out/2026-12-02_magface-showcase/work/cap 14 1440 900`.
Giovanni conferma solo: consenso del cliente e URL.

## Blocco VARIABILI (già compilato)
```
CONTENUTO_SLUG:        2026-12-02_magface-showcase
CARTELLA_CLIP:         ./clips/2026-12-02_magface-showcase/
CARTELLA_OUTPUT:       ./out/2026-12-02_magface-showcase/
PROGETTO / CLIENTE:    Magface (Bassi Group International) — https://www.magface.it/
SETTORE:               architettura e materiali
URL_SITO:              https://www.magface.it/
HOOK_PRINCIPALE:       Come spieghi una tecnologia che nessuno conosce? Con il sito giusto.
HOOK_ALTERNATIVI:      Superfici che si sostituiscono. Non si demoliscono. (titolo del sito)  |  Questo sito spiega in 5 secondi una tecnologia nuova
SEZIONI_DA_EVIDENZIARE: Tecnologia · Superfici magnetiche · Applicazioni (voci del menu del sito)
LIVELLO_CTA:           B
CTA_TESTO:             Vuoi l'anteprima del tuo nuovo sito? Scrivi SITO
DATI_REALI:            nessun numero. Citabile solo il titolo dell'hero "Superfici che si sostituiscono. Non si demoliscono." e i nomi delle sezioni del menu.
HANDLE_FIRMA:          @propagandaadv____ (TikTok: @propagandaadv0)
LINK_BIO:              https://calendly.com/info-43026/presentazione-per-sito-web
AUDIO:                 nessuno nel file; si aggiunge in app
```

## Testi e struttura previsti
- Hook (0–2 s): Come spieghi una tecnologia che nessuno conosce? Con il sito giusto.
- Callout 1–3: nomi reali delle sezioni → Tecnologia · Superfici magnetiche · Applicazioni (voci del menu del sito)
- End card: «Vuoi l'anteprima del tuo nuovo sito? Scrivi SITO» · @propagandaadv____

## Istruzione di esecuzione
> Esegui il master prompt `prompts/formati/F01_website-showcase.md` con queste variabili, usando la cattura automatica del sito (nessuna clip). Output in `out/2026-12-02_magface-showcase/`.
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
