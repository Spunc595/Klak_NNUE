# Importa le librerie che servono.
import numpy as np
import pandas as pd
from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# I dati: 5 esempi con 2 ingressi (feature1 e feature2) e la risposta giusta (label).
data = {
    'feature1': [0.1, 0.2, 0.3, 0.4, 0.5],
    'feature2': [0.5, 0.4, 0.3, 0.2, 0.1],
    'label': [0, 0, 1, 1, 1]
}

# Mette i dati in una tabella pandas.
df = pd.DataFrame(data)

# X sono gli ingressi: 5 righe e 2 colonne.
X = df[['feature1', 'feature2']].values

# y sono le risposte giuste: 0 o 1.
y = df['label'].values

# Il modello: gli strati uno dopo l'altro.
model = Sequential()

# Ogni esempio ha 2 ingressi.
model.add(keras.Input(shape=(2,)))

# Strato nascosto: 8 neuroni con ReLU.
model.add(Dense(8, activation='relu'))

# Strato di uscita: 1 neurone con sigmoide, dà un numero tra 0 e 1.
model.add(Dense(1, activation='sigmoid'))

# Mostra gli strati e quanti numeri la rete deve imparare (33).
model.summary()

# Prepara l'addestramento: perdita per risposte sì/no, ottimizzatore Adam
# e accuracy da mostrare.
model.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])

# Addestra: 1000 giri sui 5 esempi, cambiando i pesi dopo ogni esempio.
# Non stampa nessuna riga.
model.fit(X, y, epochs=1000, batch_size=1, verbose=0)

# Un esempio nuovo da provare: 1 riga e 2 colonne.
test_data = np.array([[0.2, 0.4]])

# La rete dà un numero tra 0 e 1, senza la barra di avanzamento.
prediction = model.predict(test_data, verbose=0)

# Se il numero è maggiore di 0.5 la risposta è 1, altrimenti è 0.
predicted_label = (prediction > 0.5).astype(int)

# Stampa il numero e la risposta.
print(prediction, predicted_label)
