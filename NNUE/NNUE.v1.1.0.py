# NNUE.v.1.1.0: rete piccola con divisione in training e test.
# Risultato: training accuracy 0.981, test accuracy 1.0.

# Importa le librerie.
import numpy as np
from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# Generatore di numeri a caso: con lo 0 escono sempre gli stessi numeri.
rng = np.random.default_rng(0)

# 200 esempi, ognuno con 2 numeri a caso tra 0 e 1.
X = rng.random((200, 2))

# Risposta giusta: 1 se il primo numero è maggiore del secondo, altrimenti 0.
y = (X[:, 0] > X[:, 1]).astype(int)

# Divide: 160 esempi per il training e 40 per il test.
X_training = X[:160]
y_training = y[:160]
X_test = X[160:]
y_test = y[160:]

# Il modello: 2 ingressi, 8 neuroni nascosti con ReLU, 1 uscita con sigmoide.
model = Sequential()
model.add(keras.Input(shape=(2,)))
model.add(Dense(8, activation='relu'))
model.add(Dense(1, activation='sigmoid'))

# Prepara l'addestramento: perdita per risposte sì/no, ottimizzatore Adam
# e accuracy da mostrare.
model.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])

# Addestra solo con il training: 100 giri, pesi cambiati ogni 16 esempi.
model.fit(X_training, y_training, epochs=100, batch_size=16, verbose=0)

# Misura perdita e accuracy sul training.
perdita_tr, acc_tr = model.evaluate(X_training, y_training, verbose=0)

# Misura perdita e accuracy sul test, esempi mai visti.
perdita_te, acc_te = model.evaluate(X_test, y_test, verbose=0)

# Stampa i due risultati.
print('Training: perdita', round(perdita_tr, 3), 'accuracy', round(acc_tr, 3))
print('Test: perdita', round(perdita_te, 3), 'accuracy', round(acc_te, 3))