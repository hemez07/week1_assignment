import seaborn as sns
import matplotlib.pyplot as plt
import os

def run_eda(df):
    print("\n=== RUNNING EDA (6 PLOTS) ===")

    os.makedirs("plots", exist_ok=True)

    # 1. Pairplot
    sns.pairplot(df, hue="Species")
    plt.savefig("plots/pairplot.png")
    plt.show()

    # 2. Heatmap
    plt.figure(figsize=(8, 5))
    sns.heatmap(df.iloc[:, 1:5].corr(), annot=True, linewidths=0.5)
    plt.savefig("plots/correlation_heatmap.png")
    plt.show()

    # 3. Sepal Length Histogram
    plt.figure(figsize=(6, 4))
    sns.histplot(df["SepalLengthCm"], kde=True)
    plt.savefig("plots/sepal_length_hist.png")
    plt.show()

    # 4. Petal Length Histogram
    plt.figure(figsize=(6, 4))
    sns.histplot(df["PetalLengthCm"], kde=True)
    plt.savefig("plots/petal_length_hist.png")
    plt.show()

    # 5. Boxplot: Sepal vs Species
    plt.figure(figsize=(7, 4))
    sns.boxplot(x="Species", y="SepalLengthCm", data=df)
    plt.savefig("plots/sepal_species_box.png")
    plt.show()

    # 6. Boxplot: Petal vs Species
    plt.figure(figsize=(7, 4))
    sns.boxplot(x="Species", y="PetalLengthCm", data=df)
    plt.savefig("plots/petal_species_box.png")
    plt.show()

    print("✅ All 6 plots generated & saved successfully!")
