# Analisi Big Data

Raccolta di esercitazioni universitarie dedicate
all'analisi dei dati, al Machine Learning e al Deep Learning.

## Progetti

| Progetto | Obiettivo |
|---|---|
| [Clustering](clustering/) | Segmentazione dei clienti mediante K-means e DBSCAN |
| [Regressione](regression/) | Regressione mediante reti neurali su dati immobiliari |
| [Classificazione binaria](binary-classification/) | Previsione del rischio di infarto |
| [Classificazione multiclasse](multiclass-classification/) | Classificazione delle prestazioni degli studenti |
| [Classificazione convoluzionale](convolutional-classification/) | Reti convoluzionali monodimensionali applicate a dati tabellari |

## Tecnologie

Python, Pandas, NumPy, Scikit-learn, PyTorch,
Matplotlib e Jupyter.

## Installazione

Creare un ambiente virtuale:

    python3 -m venv .venv
    source .venv/bin/activate

Installare le dipendenze:

    pip install -r requirements.txt

Per una prova rapida dalla radice del repository eseguire `MPLBACKEND=Agg python smoke.py`.
Il test usa una sola epoca, due fold e una combinazione per ricerca. Lavora in cartelle temporanee.

Per eseguire gli esperimenti completi avviare `jupyter lab`, aprire un notebook e scegliere *Restart Kernel and Run All Cells*. Usare come directory di lavoro quella del notebook.

## Dati e interpretazione dei risultati

Ogni cartella contiene in `demo/` un CSV sintetico di 500 righe con lo schema previsto. I valori sono fittizi e servono solo a verificare il flusso di esecuzione. Gli output già salvati si riferiscono agli esperimenti originali. Le metriche della demo non hanno valore scientifico.

Se si dispone del CSV originale, collocarlo accanto al notebook con il nome indicato nel README locale. Il codice dà precedenza a quel file. I CSV esterni a `demo/` sono esclusi da Git. Gli esperimenti completi richiedono più tempo, in particolare la ricerca degli iperparametri e il clustering.

## Contesto accademico

I progetti hanno finalità didattiche e sperimentali.
I modelli non sono validati per applicazioni cliniche
o per l'utilizzo in produzione.
