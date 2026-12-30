<p align="center"><img src="logo/minicompo-logo.svg" alt="minicompo" width="420"></p>

<p align="center"><b>Un monopattino elettrico con la sella che si chiude in una valigia.</b><br>Gusci stampati in 3D, telaio in metallo da barre normali, montaggio con attrezzi di casa.</p>

<p align="center"><a href="https://gabrielevierti.github.io/minicompo/"><b>Guarda la pagina, si apre mentre scorri</b></a> · <a href="README.en.md">English</a></p>

<p align="center"><img src="immagini/prototipo-aperto.jpg" alt="Minicompo aperto" width="49%"> <img src="immagini/prototipo-chiuso.jpg" alt="Minicompo chiuso a valigia" width="49%"></p>

> [!WARNING]
> **Progetto non ancora costruito.** Tutto è stato controllato solo sul modello 3D. Il prototipo in scala è un modello da tavolo: non salirci. La versione vera è pensata solo per aree private.

## A che punto siamo

| | Prototipo in scala 1:2 | Minicompo vero |
|---|---|---|
| Stato | file pronti da stampare, mai stampati | disegnato e calcolato, non comprare ancora niente |
| Chiuso | 44 × 9 × 18 cm | 87 × 18 × 35 cm |
| Materiali | 1,5 kg di PLA, 66 g di TPU, 20-33 € di minuteria | circa 845 € tutto nuovo, [conti qui](versione-vera/costi.md) |
| A cosa serve | provare movimenti, incastri e forma | girare, in aree private |

## Come si apre

Ogni ruota esce e si porta dietro il suo sportello, con un cordino e un elastico. Poi sella, piantone, testa e manubrio: otto movimenti in tutto.

<p align="center"><img src="immagini/prototipo-apertura.png" alt="Le fasi dell'apertura" width="100%"></p>

Da chiuso non resta fuori niente, neanche sotto.

<p align="center"><img src="immagini/prototipo-sotto.jpg" alt="Il fondo chiuso" width="70%"></p>

## Costruisci il prototipo

1. Leggi la [guida in PDF](prototipo-1-2/Guida%20prototipo%20Minicompo.pdf).
2. Stampa [`00-prova.3mf`](prototipo-1-2/stampa/3mf/00-prova.3mf) e controlla i cinque incastri.
3. Compra [viti, tondino, elastico e cordino](prototipo-1-2/docs/acquisti.md).
4. Stampa i piatti da 01 a 06 e prova la ruota davanti.
5. Stampa il resto e segui il [montaggio](prototipo-1-2/docs/montaggio.md).
6. Segna [cosa funziona e cosa no](prototipo-1-2/docs/cosa-provare.md).

I 3MF sono disposti per il piatto della Bambu Lab P1P. Vanno aperti e affettati in Bambu Studio: controlla filamento e anteprima prima di stampare.

## La versione vera

<p align="center"><img src="immagini/vera-aperto.jpg" alt="La versione vera aperta" width="49%"> <img src="immagini/vera-ruota.jpg" alt="La ruota che rientra e lo sportello che si chiude" width="49%"></p>

Ha lo stesso aspetto e gli stessi movimenti. Cosa è stato controllato e cosa resta aperto è scritto in [stato](versione-vera/stato.md). I file da stampare e tagliare arrivano dopo le prove del prototipo.

## Colori

Dodici combinazioni con gli stessi file, si cambia solo filamento: [scheda colori](docs/colori.md).

<p align="center"><img src="immagini/colori.jpg" alt="Le dodici combinazioni" width="80%"></p>

## Cartelle

| Cartella | Contenuto |
|---|---|
| `prototipo-1-2/stampa/3mf` | 16 piatti per P1P, numerati in ordine di stampa |
| `prototipo-1-2/stampa/stl` | 42 file, uno per pezzo, con la quantità nel nome |
| `prototipo-1-2/cad` | modello intero in STEP |
| `prototipo-1-2/docs` | acquisti, stampa, montaggio, prove |
| `prototipo-1-2/immagini` | i 67 passi di montaggio |
| `versione-vera` | stato, costi e misure da prendere |
| `logo` | logo, scritta e icona |
| `press-kit` | scheda e immagini per chi vuole parlarne |
| `index.html`, `en`, `sito` | la pagina, in italiano e in inglese |
| `strumenti` | i testi della pagina e lo script che la genera |

## Partecipa

Hai stampato il piatto di prova o montato il prototipo? [Racconta com'è andata](https://github.com/gabrielevierti/minicompo/issues/new/choose), anche se è andata male. Le regole sono in [CONTRIBUTING.md](CONTRIBUTING.md), le novità in [CHANGELOG.md](CHANGELOG.md).

Per cambiare la pagina modifica `strumenti/testi.py` e lancia `python3 strumenti/genera_sito.py`.

## Licenza

© 2026 Gabriele Vierti. Tutti i diritti riservati, vedi [LICENSE.md](LICENSE.md).
