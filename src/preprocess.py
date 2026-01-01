import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

def load_and_prepare_data(path="data/ingredients.csv"):
    df = pd.read_csv(path)

    # Encode labels
    le = LabelEncoder()
    df['label'] = le.fit_transform(df['effect'])

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        df['ingredient'], df['label'], test_size=0.2, random_state=42
    )

    return df, X_train, X_test, y_train, y_test, le
