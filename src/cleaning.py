import numpy as np

def handle_missing(df):
    print("\n✅ Handling missing values...")
    df = df.fillna(df.mean(numeric_only=True))
    df = df.fillna(df.mode().iloc[0])
    return df


def handle_outliers(df):
    print("\n✅ Handling outliers using IQR...")

    numeric_cols = ["SepalLengthCm", "SepalWidthCm",
                    "PetalLengthCm", "PetalWidthCm"]

    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1

        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        df[col] = np.where(df[col] < lower, lower, df[col])
        df[col] = np.where(df[col] > upper, upper, df[col])

    return df
