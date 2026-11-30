# 2026-12-21 · Gruppo Iride Acque — sito vetrina

## Intestazione
| | |
|---|---|
| Data / ora | lunedì 21/12/2026 · 18:30 `[BEST PRACTICE: validare con Insights]` |
| Piattaforme | Instagram + Facebook (cross-post) + TikTok `@propagandaadv0` |
| Pilastro · Funnel | Siti realizzati · Scoperta |
| Obiettivo | far conoscere il lavoro (reach, condivisioni) |
| Format | **F01 — Website Showcase** → `prompts/formati/F01_website-showcase.md` |
| Livello CTA | **A** — «Segui per altri siti realizzati» |
| Tempo di Giovanni | 0 min riprese · 10 min revisione |

> Poche informazioni sul progetto: se la cattura non è visivamente forte, sostituire con Biochem Solution o un altro cliente scelto da Giovanni.

## Checklist clip per Giovanni
**Nessuna clip da registrare.** Claude cattura il sito con `node prompts/formati/tools/capture_site.js https://gruppoirideacque.com/ out/2026-12-21_iride-acque-showcase/work/cap 14 1440 900`.
Giovanni conferma solo: consenso del cliente e URL.

## Blocco VARIABILI (già compilato)
```
CONTENUTO_SLUG:        2026-12-21_iride-acque-showcase
CARTELLA_CLIP:         ./clips/2026-12-21_iride-acque-showcase/
CARTELLA_OUTPUT:       ./out/2026-12-21_iride-acque-showcase/
PROGETTO / CLIENTE:    Gruppo Iride Acque — https://gruppoirideacque.com/
SETTORE:               servizi
URL_SITO:              https://gruppoirideacque.com/
HOOK_PRINCIPALE:       (si decide dopo aver guardato la cattura: una frase su ciò che il sito mostra davvero)
HOOK_ALTERNATIVI:      Un sito vetrina progettato per essere chiaro  |  Come si organizza un sito aziendale (sezioni reali)
SEZIONI_DA_EVIDENZIARE: da definire dalla cattura (la scheda progetto sul sito è quasi vuota)
LIVELLO_CTA:           A
CTA_TESTO:             Segui per altri siti realizzati
DATI_REALI:            nessun numero né dettaglio: la scheda non ne contiene. **Nessun claim**: il copy si scrive solo guardando i frame.
HANDLE_FIRMA:          @propagandaadv____ (TikTok: @propagandaadv0)
LINK_BIO:              https://calendly.com/info-43026/presentazione-per-sito-web
AUDIO:                 nessuno nel file; si aggiunge in app
```

## Testi e struttura previsti
- Hook (0–2 s): (si decide dopo aver guardato la cattura: una frase su ciò che il sito mostra davvero)
- Callout 1–3: nomi reali delle sezioni → da definire dalla cattura (la scheda progetto sul sito è quasi vuota)
- End card: «Segui per altri siti realizzati» · @propagandaadv____

## Istruzione di esecuzione
> Esegui il master prompt `prompts/formati/F01_website-showcase.md` con queste variabili, usando la cattura automatica del sito (nessuna clip). Output in `out/2026-12-21_iride-acque-showcase/`.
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
