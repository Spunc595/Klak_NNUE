# Klak NNUE

[Italiano](#italiano) | [English](#english)

## Italiano

Questo repository raccoglie gli esperimenti per costruire una rete di valutazione NNUE per [Klak](https://github.com/Spunc595/Klak), il mio motore scacchistico scritto in Rust.

Il progetto è didattico: voglio capire davvero come funziona una rete neurale prima di usarne una nel motore.

### Stato

Versione attuale: `NNUE.v.1.0.0.py`, il primo prototipo.

Non è ancora una NNUE e non gioca a scacchi. È una piccola rete scritta in Python con Keras (2 ingressi, 8 neuroni nascosti, 1 uscita), addestrata su 5 esempi di prova. Serve a imparare le basi: strati, perdita, addestramento e previsione.

### Prossimi passi

- Dati veri, divisi in training e test.
- Trasformare una posizione di scacchi in numeri.
- Una vera NNUE.
- Portare la rete in Rust dentro Klak.

### Come si usa

Apri il file in Google Colab (oppure in un ambiente Python con TensorFlow/Keras, numpy e pandas) ed eseguilo.

### Licenza

GPL-3.0, come Klak.

## English

This repository collects the experiments to build an NNUE evaluation network for [Klak](https://github.com/Spunc595/Klak), my chess engine written in Rust.

It is a learning project: I want to really understand how a neural network works before using one in the engine.

### Status

Current version: `NNUE.v.1.0.0.py`, the first prototype.

It is not an NNUE yet and it does not play chess. It is a small network written in Python with Keras (2 inputs, 8 hidden neurons, 1 output), trained on 5 toy examples. Its purpose is to learn the basics: layers, loss, training and prediction.

### Next steps

- Real data, split into training and test sets.
- Turning a chess position into numbers.
- A real NNUE.
- Porting the network to Rust inside Klak.

### Usage

Open the file in Google Colab (or in a Python environment with TensorFlow/Keras, numpy and pandas) and run it.

### License

GPL-3.0, same as Klak.
