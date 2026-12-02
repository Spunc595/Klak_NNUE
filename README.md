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

## Provenienza dei dati

Questo è un progetto per imparare. La rete di Klak impara dalle valutazioni di un altro mio motore, Luna.

- **Insegnante:** Luna CE v4.2.0 (sha256 `72A8E35F6F00D8AD75FAC4695D14EE6A610E235173434CC49E83FABD382C09FF`), con una ricerca a nodi fissi. Nelle prove: 1000 nodi per posizione.
- **Posizioni:** per ora create con mosse a caso. Più avanti useremo partite vere giocate da Luna.
- **Rete di Luna:** la v4.2.0 usa la stessa rete della v4.0.0. L'ho addestrata io, con una mia pipeline, su dati pubblici di Leela Chess Zero (partite T77 e T79), nella versione filtrata e convertita da Linrock: circa 1 miliardo di posizioni, circa 0,9 miliardi uniche. I dettagli sono nella repo [Luna-CE-NNUE](https://github.com/Spunc595/Luna-CE-NNUE).
- **Codice:** il codice di Luna è originale, scritto da zero. La rete di akimbo è stata solo un modello di riferimento per la rete.
- **Conoscenza ereditata:** quello che la rete di Klak impara viene quindi da Luna, e a sua volta dai dati di Lc0.
- **Licenze:** secondo un post del blog di Lc0 del 2021, i dati di Lc0 sono sotto ODbL 1.0. Il file di Linrock non ha una licenza dichiarata. Se le condizioni dell'ODbL valgano anche per una rete addestrata su quei dati è una domanda aperta e qui non la risolvo. Per questo, per ora, pubblico solo il codice (GPL-3.0) e non i dati né le reti.
- **Ringraziamenti:** a Lc0 per le partite e a Linrock per la conversione.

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

## Data provenance

This is a learning project. Klak's network learns from the evaluations of another engine of mine, Luna.

- **Teacher:** Luna CE v4.2.0 (sha256 `72A8E35F6F00D8AD75FAC4695D14EE6A610E235173434CC49E83FABD382C09FF`), searching a fixed number of nodes. In the tests: 1000 nodes per position.
- **Positions:** for now made with random moves. Later we will use real games played by Luna.
- **Luna's network:** v4.2.0 uses the same network as v4.0.0. I trained it myself, with my own pipeline, on public Leela Chess Zero data (T77 and T79 games), in the version filtered and converted by Linrock: about 1 billion positions, about 0.9 billion unique. Details are in the [Luna-CE-NNUE](https://github.com/Spunc595/Luna-CE-NNUE) repo.
- **Code:** Luna's code is original, written from scratch. The akimbo network was only a reference model for the network.
- **Inherited knowledge:** so what Klak's network learns comes from Luna, and in turn from the Lc0 data.
- **Licenses:** according to a 2021 Lc0 blog post, the Lc0 data is under ODbL 1.0. Linrock's file has no declared license. Whether the ODbL conditions also apply to a network trained on that data is an open question, and I do not settle it here. For this reason, for now, I publish only the code (GPL-3.0) and not the data or the networks.
- **Thanks:** to Lc0 for the games and to Linrock for the conversion.
