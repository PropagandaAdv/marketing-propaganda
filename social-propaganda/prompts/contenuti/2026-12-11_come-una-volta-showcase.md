# 2026-12-11 · Come una volta — il negozio online di una pasticceria

## Intestazione
| | |
|---|---|
| Data / ora | venerdì 11/12/2026 · 18:30 `[BEST PRACTICE: validare con Insights]` |
| Piattaforme | Instagram + Facebook (cross-post) + TikTok `@propagandaadv0` |
| Pilastro · Funnel | Siti realizzati · Scoperta → Conversione |
| Obiettivo | far conoscere il lavoro (reach, condivisioni) |
| Format | **F01 — Website Showcase** → `prompts/formati/F01_website-showcase.md` |
| Livello CTA | **B** — «Vuoi l'anteprima del tuo nuovo sito? Scrivi SITO» |
| Tempo di Giovanni | 0 min riprese · 10 min revisione |

> Cattura SOLO le pagine pubbliche (home, categoria, prodotto). Niente login, carrello, checkout, form.

## Checklist clip per Giovanni
**Nessuna clip da registrare.** Claude cattura il sito con `node prompts/formati/tools/capture_site.js https://www.comeunavolta.shop/ out/2026-12-11_come-una-volta-showcase/work/cap 14 1440 900`.
Giovanni conferma solo: consenso del cliente e URL.

## Blocco VARIABILI (già compilato)
```
CONTENUTO_SLUG:        2026-12-11_come-una-volta-showcase
CARTELLA_CLIP:         ./clips/2026-12-11_come-una-volta-showcase/
CARTELLA_OUTPUT:       ./out/2026-12-11_come-una-volta-showcase/
PROGETTO / CLIENTE:    Come una volta — https://www.comeunavolta.shop/
SETTORE:               food e pasticceria
URL_SITO:              https://www.comeunavolta.shop/
HOOK_PRINCIPALE:       Una pasticceria che vende solo online: ecco il suo negozio.
HOOK_ALTERNATIVI:      Come si fa sembrare "artigianale" uno schermo?  |  Un e-commerce di pasticceria progettato da zero
SEZIONI_DA_EVIDENZIARE: home, pagina prodotto, navigazione (da scegliere dopo la cattura; mai carrello o checkout)
LIVELLO_CTA:           B
CTA_TESTO:             Vuoi l'anteprima del tuo nuovo sito? Scrivi SITO
DATI_REALI:            Fatturato medio mensile dell'e-commerce ~3.500 € dopo circa 6 mesi (dichiarato nella scheda progetto del sito): usarlo **solo in caption**, con "dato dichiarato", mai a schermo come promessa.
HANDLE_FIRMA:          @propagandaadv____ (TikTok: @propagandaadv0)
LINK_BIO:              https://calendly.com/info-43026/presentazione-per-sito-web
AUDIO:                 nessuno nel file; si aggiunge in app
```

## Testi e struttura previsti
- Hook (0–2 s): Una pasticceria che vende solo online: ecco il suo negozio.
- Callout 1–3: nomi reali delle sezioni → home, pagina prodotto, navigazione (da scegliere dopo la cattura; mai carrello o checkout)
- End card: «Vuoi l'anteprima del tuo nuovo sito? Scrivi SITO» · @propagandaadv____

## Istruzione di esecuzione
> Esegui il master prompt `prompts/formati/F01_website-showcase.md` con queste variabili, usando la cattura automatica del sito (nessuna clip). Output in `out/2026-12-11_come-una-volta-showcase/`.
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
