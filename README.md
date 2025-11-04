# Project : Iris Dataset Cleaning + EDA + Feature Engineering

## Dataset
Iris Dataset  
Source: Kaggle / UCI  https://www.kaggle.com/datasets/uciml/iris

## Steps Performed
✅ EDA  
✅ Missing-value handling  
✅ Outlier detection using IQR  
✅ Feature engineering  
✅ Scaling  

## How to Run
1. Activate virtual environment
py -3 -m venv .venv
.venv\Scripts\activate
2. Install dependencies:

pip install -r requirements.txt
3. Run the script:
   python src/main.py --dataset_csv data/raw/iris.csv

## Output Files
- plots/ → All charts
- data/processed/processed_iris.csv
