# Reel Magface — Website Showcase (F01) — 02/12/2026

## File
| File | Cosa è |
|---|---|
| `video_9x16.mp4` | Reel finale, 1080×1920, 30 fps, H.264, 18 s, senza audio |
| `video_9x16_clean.mp4` | Stesso montaggio senza testi né end card (16 s), per riuso o testi nativi |
| `cover.jpg` | Copertina 1080×1920 |
| `cover_grid.jpg` | Ritaglio 1080×1350 per la griglia Instagram (verificato: hook e sito interi) |
| `caption.md` | 3 caption IG/FB, 3 TikTok, hashtag, testo alternativo, primo commento, audio, checklist |
| `work/` | Script di costruzione (`capture_scenes.js`, `assemble_site.py`, `compose.py`) |

## Struttura del video (120 BPM, un colpo ogni 0,5 s)
| Secondi | Scena | Testo |
|---|---|---|
| 0–2 | Hero del sito | «Come spieghi una tecnologia?» |
| 2–4 | Hero del sito | «Con il sito giusto.» |
| 4–8 | Sezione «Nuovo standard di posa» | pillola con il nome della sezione |
| 8–12 | Sezione «Prestazioni e compatibilità» | pillola |
| 12–16 | Sezione «Applicazioni» | pillola |
| 16–18 | End card | «Sito web realizzato da Propaganda Adv · Vuoi l’anteprima del tuo nuovo sito? · Scrivi SITO · @propagandaadv____» |

## Come ri-renderizzare (cambiare testi, durata, scene)
Servono `node` con Playwright, `ffmpeg`, `python3` con Pillow e il font Poppins (`npm pack @fontsource/poppins@5.0.8`, decomprimere e indicare la cartella con `POPPINS_DIR=.../package/files/`).
```bash
cd out/2026-12-02_magface-showcase/work
node capture_scenes.js "$PWD"          # registra le 4 scene del sito (banner cookie su "Rifiuta", nessun form)
python3 assemble_site.py               # frame -> site_raw.mp4 (16 s, tagli a 0/4/8/12)
python3 compose.py                     # cornice, testi, end card, video, cover
```
- **Testi:** in `compose.py` (`hook(...)`, `CALL`, end card).
- **Sezioni mostrate:** `TARGETS` in `capture_scenes.js` (titoli reali del sito).
- **Durata scene:** `SCENES` e `SC` in `assemble_site.py` (ogni scena 4 s).

## Note di controllo qualità
- Frame 0: hook già leggibile; nessun banner cookie, barra del browser o dato personale in nessun frame campionato (1 ogni ~1,5 s).
- La hero del sito ruota da sola: la cattura parte quando compare «Superfici che si sostituiscono» e la slide resta visibile per tutta la scena. Non è stata usata la slide «La prima posa magnetica a secco brevettata al mondo»: è un'affermazione del cliente che non è in `DATI_REALI`.
- Nessun numero a schermo. Il testo alternativo e la caption citano solo il titolo del sito e i nomi delle sezioni.
- Il sito di Magface è mostrato com'è, senza modifiche.
