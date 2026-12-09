import pandas as pd

df = pd.read_csv("data/dataset/arXiv_scientific_dataset.csv")

print(df.head())
print(df.columns)
print(df.shape)