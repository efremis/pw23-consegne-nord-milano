# Analisi economica – caso Panificio Larovere S.r.l.

**Studente:** Simone Efrem Ferrara · **Matricola:** 0312300147 · **Traccia Pegaso:** 23.

L’azienda reale di riferimento è Panificio Larovere S.r.l. di Cusano Milanino. I cinque ordini, le quantità, la capacità dei mezzi, le tariffe e i tempi di servizio costituiscono un’istanza didattica costruita per il progetto, non dati aziendali riservati o dichiarati dal panificio.

## Confronto dei risultati aggiornati

| Indicatore | Scenario A: un furgone | Scenario B: due furgoni |
|---|---:|---:|
| Capacità per veicolo | 900 kg | 450 kg |
| Merce distribuita | 780 kg | 780 kg |
| Distanza complessiva | 21,3 km | 22,3 km |
| Durata di completamento | 129,15 minuti | 84,85 minuti |
| Noleggio giornaliero | 105,00 € | 116,00 € |
| Costi chilometrici | 14,70 € | 11,60 € |
| Costo degli autisti | 39,61 € | 46,45 € |
| **Costo totale** | **159,30 €** | **174,04 €** |

Nelle condizioni iniziali il furgone unico costa circa **14,74 €** in meno; i due furgoni completano i giri circa **44,31 minuti prima**. I costi degli autisti sono ricavati sommando le durate dei mezzi, mentre il tempo di completamento dello scenario B coincide con la durata del percorso più lungo.

## Soglie economiche

- Pareggio variando il costo al chilometro del furgone grande: **1,3820 €/km**.
- Pareggio variando il noleggio giornaliero di ciascun furgone piccolo: **50,63 €**.

I risultati dipendono dalla matrice direzionale delle distanze stradali tra comuni, ricavata con un criterio uniforme dalle tratte automobilistiche in modalità taxi pubblicate da Rome2Rio. Le 30 fonti sono in `dati/fonti_distanze_direzionali.csv`. Non si tratta di distanze tra numeri civici di clienti effettivi.

## Esecuzione

Dalla cartella principale della repository:

```bash
python main.py
python analisi/src/analisi_economica.py
python -m unittest discover -s tests -v
```

- Modello di calcolo: `analisi/src/analisi_economica.py`.
- Risultati: `analisi/risultati/analisi_economica.json` e CSV nella stessa cartella.
- Analisi di sensibilità: `analisi/risultati/sensibilita_*.csv`.
- Grafici: `analisi/risultati/grafici/`.
- Documentazione dell'azienda: https://www.panificiolarovere.it/

La storia dei commit precedente nella repository pubblica non viene alterata dai file di aggiornamento: la pubblicazione va effettuata dall’account dello studente.
