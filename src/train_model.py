import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Embedding, GlobalAveragePooling1D
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences

from preprocess import load_and_prepare_data

def train_model():
    df, X_train, X_test, y_train, y_test, label_encoder = load_and_prepare_data()

    tokenizer = Tokenizer(num_words=2000)
    tokenizer.fit_on_texts(df['ingredient'])

    # Convert text to sequences
    X_train_seq = tokenizer.texts_to_sequences(X_train)
    X_test_seq = tokenizer.texts_to_sequences(X_test)

    X_train_pad = pad_sequences(X_train_seq, maxlen=10)
    X_test_pad = pad_sequences(X_test_seq, maxlen=10)

    model = Sequential([
        Embedding(2000, 16),
        GlobalAveragePooling1D(),
        Dense(16, activation="relu"),
        Dense(len(df['label'].unique()), activation="softmax")
    ])

    model.compile(loss="sparse_categorical_crossentropy",
                  optimizer="adam",
                  metrics=["accuracy"])

    model.fit(X_train_pad, np.array(y_train), epochs=30, batch_size=4)

    model.save("models/ingredient_classifier.h5")

    # Save tokenizer + label encoder
    import pickle
    with open("models/tokenizer.pkl", "wb") as f:
        pickle.dump(tokenizer, f)

    with open("models/label_encoder.pkl", "wb") as f:
        pickle.dump(label_encoder, f)

    print("Model trained and saved!")

if __name__ == "__main__":
    train_model()
