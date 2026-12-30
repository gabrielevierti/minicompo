# Stampa del prototipo 1:2 sulla P1P

I file sono in `stampa/3mf`, un piatto per file, già girati e con pareti e riempimento dentro. Aprili in Bambu Studio, scegli P1P, il tuo filamento e lo strato da 0,20 mm.
Bambu Studio mostra pareti e riempimento come "intervallo di altezza" sotto ogni pezzo: se li cambi, cambiali lì.

- Supporti: **spenti in tutti i piatti**. Sono tutti pezzi con una faccia piana giù e pendenze a 45 gradi.
- Un colore per piatto: non serve l'AMS.
- Tempi: stima di circa un'ora ogni 20-25 g. Quello vero lo dà Bambu Studio dopo lo slicing.

## Ordine

| N. | File | Colore | Grammi | Che cosa c'è | Pareti / riempimento |
|---|---|---|---|---|---|
| 0 | 00-prova | petrolio, o quello che hai | 21 | incastri di prova, circa un'ora | 4 / 25% |
| 1 | 01-petrolio-telaio-ruote | petrolio | 162 | forcelle, perni, lingue | 4-5 / 15-30% |
| 2 | 02-petrolio-bracci-guide | petrolio | 83 | bracci, guide, leve, coprimozzi, mezzaluna | 4-5 / 40-60% |
| 3 | 03-arancio-ruote-comandi | arancio | 87 | mozzi, levette, maniglia, manopole, bottone, pomello | 4-5 / 20-100% |
| 4 | 04-nero-tpu-gomme | nero TPU | 66 | gomme e manopole del manubrio | 3-4 / 25% |
| 5 | 05-avorio-muso-coda-sportelli | avorio | 185 | muso alto, coda alta, due sportelli | 3-4 / 15-40% |
| 6 | 06-arancio-piastre | arancio | 67 | piastra del muso e della coda | 4 / 25% |
| 7 | 07-avorio-gusci-ruota | avorio | 202 | i due gusci delle ruote | 3 / 15% |
| 8 | 08-arancio-ponte | arancio | 44 | il ponte | 3 / 20% |
| 9 | 09-petrolio-pancia | petrolio | 213 | la pancia | 3 / 15% |
| 10 | 10-avorio-scocca-alta | avorio | 143 | la scocca alta con il nome | 3 / 15% |
| 11 | 11-petrolio-piantone-testa | petrolio | 170 | piantone, testa, gambe della sella, un cavalletto | 3-4 / 15-40% |
| 12 | 12-petrolio-sella-barre-pedane | petrolio | 130 | cuscino, pedane, canna, mezze barre, fondi del nome, un cavalletto | 3-5 / 8-100% |
| 13 | 13-bianco-luce, 14-ambra-luci, 15-rosso-luce | tre colori | 3 | le luci | 3 / 100% |

L'ordine è quello del montaggio: con i piatti da 00 a 06 monti e provi subito la ruota davanti con il suo sportello, che è la parte più delicata. Se lì qualcosa non va, non hai ancora stampato le scocche grandi.

## Impostazioni

- PLA: profilo Bambu PLA Basic o quello della tua bobina, strato 0,20 mm.
- Scocca alta e pancia sono lunghe 238 mm e stanno sul piatto con 9 mm per parte. Piatto pulito, e una tesa (brim) da 3 mm se gli angoli si alzano.
- TPU: 95A, asciutto, mai dall'AMS, velocità di volume bassa (circa 3 mm³/s), ritrazione corta.
- Muso, coda e testa hanno ponti lunghi fino a 48 mm sotto il tetto: la prima riga può pendere un po', resta all'interno.

## Come leggere il piatto di prova

Stacca i pezzi dai ponticelli e pulisci i bordi. Ti servono un pezzo di barra da 3 mm, una vite M3 e la brugola.

| Prova | Va bene se | Se è duro | Se è lasco |
|---|---|---|---|
| Asta nei fori 3,0-3,4 | nel 3,1 entra spingendo, nel 3,3 scorre | compensazione fori X-Y +0,05 mm, poi ristampa | compensazione fori -0,05 mm |
| Vite nei fori 2,5-2,7 | nel 2,6 morde e non crepa | allarga con una punta da 2,7 | stringi meno, o 5 pareti |
| Gamba della maniglia nella finestra | scatta, poi non esce tirando piano | lima i dentini | va bene lo stesso, la maniglia balla un po' |
| Cerniera: orecchio, guancia e due pezzetti di asta | l'asta cade in tutte e due le tacche e tiene | passa una lima tonda nella feritoia | nessun problema fino a mezzo millimetro di gioco |
| Angolo dello sportello nella guida | il piolo corre in tutta la scanalatura senza fermarsi alla curva | carta 240 sul piolo | fino a mezzo millimetro va bene |

Cambia una cosa sola per volta e ristampa la prova: costa un'ora. Quando i cinque incastri vanno, usa le stesse impostazioni per tutto il resto.

## Che cosa non è ancora provato

Tutto questo è stato controllato sul modello 3D, non su un pezzo stampato. I punti da guardare per primi: la linguetta del bottone (si piega a ogni uso), la lunghezza del cordino e la forza degli elastici, che si trovano solo provando. È un modello da tavolo: non salirci e non caricarlo.
