# Fase 1 — BLOCCATA: profilo reference non accessibile

Data verifica: 2026-11-30

## Cosa è stato provato [OSSERVATO]
| URL | Esito |
|---|---|
| https://www.instagram.com/ayzz.thedesigner/ | HTTP 200 ma solo pagina di login Instagram: nessun post, numero, caption o durata leggibile |
| https://www.instagram.com/propagandaadv____/ | idem (login wall) |
| https://propagandaadv.com | leggibile (vedi `fonti_staging_propaganda.md`) |

L'ambiente cloud non ha una sessione Instagram autenticata né un browser collegato al tuo computer.
Come da regola del piano **non ricostruisco nulla a memoria**: nessun post, numero o formato del creator è stato inventato.

## Cosa serve per sbloccare (una delle due strade)
**A. Materiale manuale (più veloce)** — carica in `01_analisi/input_giovanni/`:
1. 10–15 link a Reel del reference, di cui almeno 5 tra i più visti e 5 recenti;
2. screenshot della griglia (dall'alto, 3 schermate) con i contatori visibili;
3. per ogni Reel scelto, se puoi: screenshot dei numeri (views/like/commenti) e della caption;
4. screenshot della bio, dei highlight e del link in bio del reference.

**B. Sessione autenticata** — avviare questa stessa sessione su una macchina collegata (Remote Control / Claude in Chrome) con Instagram già loggato.

## Per l'Audit (Fase 2) servono anche
- 6–9 screenshot del profilo Propaganda Adv: bio, link in bio, highlight, ultimi 12 post, e se vuoi gli Insights degli ultimi 30 giorni;
- link TikTok (quello fornito in precedenza era Instagram) e link pagina Facebook.
