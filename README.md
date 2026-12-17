# Percorsi di consegna – caso Panificio Larovere S.r.l.

**Studente:** Simone Efrem Ferrara · **Matricola:** 0312300147 · **Traccia:** 23, La digitalizzazione dell’impresa (L-31).

L'impresa di riferimento è **Panificio Larovere S.r.l.**, laboratorio reale di pane e prodotti da forno con sede in via Giuseppe Zucchi 39/G a Cusano Milanino (MI). L'attività, le categorie merceologiche e il tipo di clientela sono descritti sul [sito ufficiale](https://www.panificiolarovere.it/). **Gli ordini, le destinazioni specifiche dei clienti, i costi e le dotazioni dei mezzi costituiscono ipotesi del caso di studio**, non dati dichiarati dalla società.

La rete rappresenta sei comuni del Nord Milano: deposito territoriale Cusano Milanino, destinazioni Sesto San Giovanni, Cinisello Balsamo, Bresso, Cormano e Paderno Dugnano. Ogni direzione della matrice contiene una **distanza su strada pubblicata da Rome2Rio in modalità taxi**. La fonte puntuale dei 30 collegamenti è riportata in `dati/fonti_distanze_direzionali.csv`. Si tratta di distanze tra comuni, non fra indirizzi commerciali esatti; non sono dati estratti da Google Maps.

## Esecuzione

Richiede Python 3.10+ e la sola libreria standard.

```bash
python main.py
python analisi/src/analisi_economica.py
python -m unittest discover -s tests -v
```

Il sito statico si apre con `docs/index.html`; dopo il caricamento su GitHub si pubblica da `main` → `/docs` in **Settings → Pages**. Una versione HTML autonoma è inclusa in `Sito_Offline_Apri_Questo.html`.

## Contenuto

- `dati/`: istanza JSON, CSV e collegamenti fonte.
- `src/logistica/`: lettura e validazione dei dati, enumerazione completa e grafi SVG.
- `risultati/`: percorsi, permutazioni, partizioni e costi base.
- `analisi/`: analisi dei costi e tabelle di sensibilità.
- `docs/`: pagina web pubblicabile, tabelle e diagrammi.
- `tests/`: controlli automatici di vincoli e ottimalità.

## Fonti aziendali

- https://www.panificiolarovere.it/
- https://www.panificiolarovere.it/contatti/
- https://www.panificiolarovere.it/prodotti/
- https://www.panificiolarovere.it/clienti/
- https://www.panificiolarovere.it/il-laboratorio/
