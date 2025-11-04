from sklearn.preprocessing import StandardScaler

def feature_engineering(df):
    print("\n=== FEATURE ENGINEERING ===")

    # 1. Sepal ratio
    df["SepalRatio"] = df["SepalLengthCm"] / df["SepalWidthCm"]

    # 2. Petal ratio
    df["PetalRatio"] = df["PetalLengthCm"] / df["PetalWidthCm"]

    # 3. Petal size category
    df["PetalSize"] = df["PetalLengthCm"].apply(
        lambda x: "Small" if x < 3 else ("Medium" if x < 5 else "Large")
    )

    print("✅ Features created")
    return df


def scale_features(df):
    print("\n=== SCALING NUMERIC FEATURES ===")

    numeric_cols = [
        "SepalLengthCm",
        "SepalWidthCm",
        "PetalLengthCm",
        "PetalWidthCm",
        "SepalRatio",
        "PetalRatio",
    ]

    scaler = StandardScaler()
    df[numeric_cols] = scaler.fit_transform(df[numeric_cols])

    print("✅ Scaling done")
    return df
