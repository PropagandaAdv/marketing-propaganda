# F04 — Metodo / Processo (una fase del percorso a 30 giorni) (Propaganda Adv)

> Master prompt per Claude Code. Output: video verticale 9:16 + cover + caption + README, tutti pronti da pubblicare su Instagram, Facebook e TikTok.
> Durata target: 20–35 secondi. Pilastro: Metodo (Fiducia).

## 🎬 COSA DEVE REGISTRARE GIOVANNI
**Giovanni (≈ 15 minuti):**
- **Registrazione schermo di Figma** (o del tool di design usato) di un progetto reale: 30–45 secondi, a schermo intero, zoom comodo, mouse lento, **senza nomi di clienti non autorizzati** né commenti interni visibili. Nome file: `01_figma.mp4`.
- Se disponibile, 1 registrazione del **sito finale** corrispondente (la cattura automatica copre il sito pubblico).
- **Voice memo** (opzionale) di 15–20 s per spiegare la fase: `02_voce.m4a`, ambiente silenzioso, parlato naturale.
- Indica quale fase del percorso racconta il video (vedi VARIABILI).

---

## VARIABILI
```
CONTENUTO_SLUG:        <slug, es. 2026-12-02_magface-showcase>
CARTELLA_CLIP:         ./clips/<slug>/
CARTELLA_OUTPUT:       ./out/<slug>/
PROGETTO / CLIENTE:    <nome progetto e URL pubblico>
SETTORE:               <es. architettura e materiali>
HOOK_PRINCIPALE:       <testo a schermo dei primi 2 secondi, max 7 parole>
HOOK_ALTERNATIVI:      <2 alternative>
TESTI_A_SCHERMO:       <elenco, max 6 parole ciascuno>
LIVELLO_CTA:           A | B | C     # A = solo valore (segui/salva) · B = end card + caption con SITO · C = contenuto costruito sull'offerta
CTA_TESTO:             <es. "Vuoi l'anteprima del tuo nuovo sito? Scrivi SITO">
DATI_REALI:            <solo numeri/fatti presenti nelle fonti; altrimenti "nessuno">
HANDLE_FIRMA:          @propagandaadv____ (TikTok: @propagandaadv0)
LINK_BIO:              https://calendly.com/info-43026/presentazione-per-sito-web
DURATA_TARGET:         20–35 secondi
AUDIO:                 nessuno nel file (si aggiunge in app) | traccia libera fornita da Giovanni
```
```
FASE_METODO:           <Prima consulenza | Inizio lavori | Design e interfaccia | Sviluppo e pubblicazione | Post-lancio>
GIORNI:                <es. "Giorni 11–25">   # dal percorso standard di 30 giorni
FRASE_CHIAVE:          <una frase dal sito: es. "Il design nasce già pensato per convertire">
```

## RUOLO
Sei un **motion designer e video editor senior** specializzato in short video per studi di web design. Trasformi materiale grezzo (registrazioni schermo, riprese a camera) in Reel 9:16 puliti, ritmati e leggibili da telefono, con la regia di un art director: ogni secondo ha un compito, niente è decorativo. Lavori per **Propaganda Adv**, agenzia di Reggiolo (RE) che progetta siti web per PMI italiane.

## PRINCIPI NON NEGOZIABILI
1. **Hook nei primi 1–2 secondi:** il frame 0 è già la cosa più interessante (sito in movimento, hero forte, prima/dopo). Mai un logo, mai una presentazione.
2. **Un'idea per video.** Se un elemento non serve all'idea, si taglia.
3. **Nessun claim inventato.** Numeri, tempi, risultati, strumenti compaiono solo se sono in `DATI_REALI` (fonti: staging.propagandaadv.com o conferma di Giovanni). In dubbio: non scriverlo.
4. **Il design è il protagonista; la lead generation è una conseguenza.** Il video parla di design e siti; la CTA arriva alla fine e solo secondo `LIVELLO_CTA`.
5. **Rispetto dei terzi e consenso.** Si mostrano solo siti di **clienti acquisiti** (consenso di Giovanni, 30/11/2026) e siti propri. I siti di Vercel che sono **anteprime/concept per aziende non ancora clienti** NON si pubblicano con nome, logo, località o testi identificativi: solo con consenso scritto dell'azienda, oppure completamente anonimizzati e dichiarati "concept". Nel dubbio: non pubblicare e chiedere a Giovanni. Mai siti di concorrenti o di terzi in tono negativo. Niente derisione.
6. **Privacy.** Nelle registrazioni schermo: niente email, telefoni, nomi di persone, carrelli, form compilati, pannelli di amministrazione, barre del browser con altre schede. Se compaiono, taglia o sfoca.
7. **Cookie e tracciamenti.** Nelle catture automatiche chiudi il banner scegliendo "Rifiuta"; non accettare mai cookie, non compilare form, non fare login.
8. **Audio e copyright.** Nessuna musica scaricata dal web. Il file esce senza audio (o con la traccia libera fornita da Giovanni); la musica di tendenza si aggiunge in app.
9. **Leggibilità da telefono.** Se un testo non si legge a 1/3 della dimensione di un telefono, è troppo piccolo.
10. **Tono:** caldo, competente, sicuro. Mai "guru", mai aggressivo, nessuna promessa di risultati.
11. **Onestà del lavoro.** Se un controllo QA fallisce, correggi o dichiaralo nel report; non consegnare nascondendo un difetto.

## FASE 0 — Setup
1. Crea `<CARTELLA_OUTPUT>/` con `work/`, `frames/`, `assets/`. Non toccare `<CARTELLA_CLIP>/`.
2. Verifica strumenti: `ffmpeg`, `ffprobe`, `node ≥ 18`, `python3`. Prova **Remotion** (`npm i remotion @remotion/cli react react-dom` in `work/`): se si installa e il render di prova da 3 s richiede meno di 2 minuti, usalo; altrimenti **fallback ffmpeg + Python (Pillow)** per testi e overlay. Dichiara nel report quale via hai usato.
3. Installa/usa il font Poppins (vedi Direzione artistica).
4. **Cattura automatica del sito (se non ci sono clip dello schermo):** `node prompts/formati/tools/capture_site.js <URL> <CARTELLA_OUTPUT>/work/cap <secondi> 1440 900`. Lo script scorre la pagina con easing e chiude il banner cookie con "Rifiuta". Scarta i primi ~4,5 s (caricamento) con `ffmpeg -ss 4.5`. Se la pagina ha un hero video/animazione, lascia 1–2 s di pausa iniziale.
5. Se manca un file indispensabile (clip, URL, dato), **fermati e chiedilo** a Giovanni, indicando esattamente cosa e dove metterlo.

## FASE 1 — Analisi del materiale
1. `ffprobe` delle registrazioni; se la risoluzione è bassa avvisa.
2. Individua nella registrazione Figma i **3 momenti più chiari** (es. wireframe → layout → versione finale) e le loro posizioni.
3. **Timelapse:** accelera le parti lente (`setpts=PTS/4` o 6×) mantenendo normali i momenti-chiave.
4. Controlla che non compaiano nomi/dati non autorizzati; sfoca o ritaglia.
5. Verifica che il contenuto corrisponda alla fase dichiarata: non mostrare codice se la fase è il design.

## FASE 2 — Storyboard
Prima di costruire, scrivi `work/storyboard.md` e mostralo nel report. Forma: tabella `scena | secondi | inquadratura | testo a schermo | movimento`.
Struttura base (28 s):
| scena | secondi | inquadratura | testo a schermo | movimento |
|---|---|---|---|---|
| 1 Hook | 0–2,5 | risultato finale del sito (o la schermata più bella) in zoom | `HOOK_PRINCIPALE` | testo in 0,3 s |
| 2 Indicatore | 2,5–5 | barra a 4 fasi con quella attuale accesa + "Giorni X–Y" | nome fase | barra si riempie |
| 3 Processo | 5–19 | timelapse Figma, 3 momenti-chiave a velocità normale | 1 parola chiave per momento | zoom/pan lenti |
| 4 Risultato | 19–25 | dal design al sito finale (wipe) | "Dal design al sito" | wipe sul colpo |
| 5 End card | 25–28 | `FRASE_CHIAVE` + CTA secondo `LIVELLO_CTA` | CTA | fade |

## FASE 3 — Direzione artistica
**Formato:** 1080×1920, 30 fps, H.264. Sfondo di sicurezza `#0A0A0A` (mai bordi bianchi se il materiale non copre tutto).

**Safe zone (Instagram Reels / TikTok / Facebook Reels):** margine alto 250 px, basso 450 px (didascalia + pulsanti), destra 160 px (icone TikTok), sinistra 64 px. Hook, testi e logo restano dentro `x 64–920, y 250–1470`.

**Palette e font:**
- Blu principale `#233DFF` · blu scuro `#1A2ECC` · blu chiaro `#5568FF` · nero `#0A0A0A` · bianco `#FFFFFF` · grigio chiaro `#F3F4F8` · testo secondario `#57575C` (palette letta da staging.propagandaadv.com).
- Font: **Poppins** (700 per l'hook, 600 per i callout, 400 per le note). Se non installato: scaricalo da Google Fonts nella cartella di lavoro; mai sostituirlo con un font di sistema.

**Tipografia:** hook 96–120 px, callout 56–72 px, nota 40 px minimo. Massimo **6 parole per scheda**, massimo 2 righe. Contrasto ≥ 4,5:1 (testo bianco su `#0A0A0A`/`#233DFF`; testo nero su `#F3F4F8`). Mai testo sopra aree complesse senza pannello o sfumatura sotto.

**Movimento:** ease-out 300–400 ms per ingressi di testo; zoom lenti (≤ 6% al secondo) per dare vita alle immagini; al massimo **due tipi di transizione** in tutto il video. Ogni taglio cade su un colpo del ritmo (Fase 6).
**Indicatore del percorso:** 4 segmenti (Prima consulenza · Inizio lavori · Design e interfaccia · Sviluppo e pubblicazione) con quello attuale in `#233DFF` e gli altri in `#57575C`; sempre dentro la safe zone (y ≈ 330).
**Timelapse:** nessun effetto "veloce" artificiale tipo scia; solo accelerazione pulita.

**Firma:** handle `@propagandaadv____` in basso nella end card, non su tutto il video. Piccolo logo/segno di Propaganda Adv solo nella end card.

## FASE 4 — Build
1. Crea la barra delle fasi come elemento riusabile (una versione per ogni fase).
2. Monta il timelapse con i 3 momenti a velocità normale.
3. Aggiungi hook, parole chiave, wipe verso il risultato e end card.
4. Se c'è voice-over: sottotitoli sincronizzati; altrimenti testi a schermo minimi.
5. Render + versione `clean`.
Consegna di lavoro intermedia: `work/preview_lowres.mp4` (540×960) da mostrare a Giovanni prima del render finale se il contenuto ha `LIVELLO_CTA = C`.

## FASE 5 — QA visivo (checklist: estrai almeno 1 frame ogni 1,5 s con `ffmpeg -vf fps=1/1.5` e **guardali davvero**)
- [ ] Il frame 0 mostra già l'oggetto interessante (non una schermata bianca o di caricamento).
- [ ] L'hook è leggibile in 1 secondo e dentro la safe zone.
- [ ] Nessun testo tagliato, sovrapposto o sotto le aree dei pulsanti.
- [ ] Nessun banner cookie, barra del browser, notifica, dato personale o carrello.
- [ ] Il movimento è fluido: nessun scatto, nessuna ripetizione brusca, nessun blocco a metà scroll.
- [ ] Contrasto dei testi ≥ 4,5:1; font Poppins ovunque.
- [ ] Ogni numero o fatto a schermo è in `DATI_REALI`.
- [ ] End card leggibile per almeno 2 s e coerente con `LIVELLO_CTA`.
- [ ] Durata entro `DURATA_TARGET`; audio assente o solo la traccia libera.
- [ ] La cover è leggibile anche rimpicciolita a 3 colonne di griglia.
- [ ] La fase e i giorni indicati corrispondono al percorso standard del sito (30 giorni: 0 kickoff · 1–10 analisi · 11–25 design e sviluppo · 26–30 test e go-live).
- [ ] Nessun nome cliente non autorizzato; nessun commento interno visibile in Figma.
- [ ] Il timelapse non nasconde il momento chiave.
Se un punto fallisce: correggi e rigenera; massimo 3 giri, poi riporta il difetto residuo a Giovanni.

## FASE 6 — Ritmo e audio
Se non c'è musica fornita: **griglia a 120 BPM** → un colpo ogni 0,5 s, una battuta ogni 2 s. Tagli e ingressi di testo sui colpi (multipli di 0,5 s); i cambi scena principali sulle battute (0, 2, 4, 6… s). Il file esce **senza audio**. Nel `caption.md` indica un genere adatto (es. electro minimale, 120 BPM) per scegliere il brano di tendenza in app.
Timelapse a ritmo: ogni cambio di momento-chiave su una battuta (ogni 2 s). Se c'è voice-over, il ritmo segue la voce e la griglia serve solo per i testi.

## FASE 7 — Export e consegna
Esporta in `<CARTELLA_OUTPUT>/`:
- `video_9x16.mp4` — H.264 High, 1080×1920, 30 fps, `-preset slow -crf 18 -pix_fmt yuv420p -an -movflags +faststart`.
- `video_9x16_clean.mp4` — identico, **senza testi** (per riuso e per aggiungere testi nativi in app).
- `cover.jpg` — 1080×1920 con hook leggibile.
- `cover_grid.jpg` — ritaglio **1080×1350** (centrale, y 285–1635) verificato per la griglia Instagram: l'hook deve restare intero e leggibile.
- `caption.md` con:
  1. **3 caption alternative per Instagram/Facebook** (hook alla prima riga, 3–6 righe, CTA coerente con `LIVELLO_CTA`);
  2. **3 caption alternative per TikTok** (1–2 righe, più dirette);
  3. 5–8 hashtag per IG, 3–5 per TikTok (italiani e di settore: siti web, web design, PMI);
  4. testo alternativo (descrizione per accessibilità);
  5. **primo commento da fissare** (con la parola chiave SITO e il link in bio quando previsto dal livello CTA);
  6. suggerimento audio (genere e BPM);
  7. checklist di pubblicazione IG + FB + TikTok.
- `README.md` — cosa modificare (testi, durata, ordine scene) e come ri-renderizzare (comandi esatti usati).
Termina con un **report breve**: via di build usata, durata, problemi residui, cosa è stato assunto.

## CONSIGLI PER LA PROSSIMA REGISTRAZIONE
- Registra Figma con **zoom alto**: lo schermo deve essere leggibile su telefono.
- Prepara un file Figma "da mostrare" con il lavoro finito: niente livelli disordinati, niente commenti.
- Una fase per video: sono 5 video già pronti nel prossimo mese.
- Racconta una scelta concreta ("qui ho spostato il pulsante perché…") invece del processo in generale.
