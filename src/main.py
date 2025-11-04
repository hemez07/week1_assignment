import argparse
import pandas as pd
from eda import run_eda
from cleaning import handle_missing, handle_outliers
from features import feature_engineering, scale_features

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset_csv", type=str, required=True)
    args = parser.parse_args()

    print(f"\n✅ Loading dataset: {args.dataset_csv}")
    df = pd.read_csv(args.dataset_csv)

    print("\n=== BASIC INFO ===")
    print(df.info())

    print("\n=== SUMMARY STATISTICS ===")
    print(df.describe(include="all"))

    # ✅ Run EDA
    run_eda(df)

    # ✅ Cleaning
    print("\n=== MISSING VALUES BEFORE ===")
    print(df.isnull().sum())
    df = handle_missing(df)
    df = handle_outliers(df)

    # ✅ Feature Engineering
    df = feature_engineering(df)

    # ✅ Scaling
    df = scale_features(df)

    # ✅ Save processed dataset
    output_path = "data/processed/processed_iris.csv"
    df.to_csv(output_path, index=False)
    print(f"\n✅ Processed dataset saved to {output_path}")
    print("\n🎉 Project Completed Successfully!")


if __name__ == "__main__":
    main()
