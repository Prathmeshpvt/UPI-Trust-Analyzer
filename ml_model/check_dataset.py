import pandas as pd

data = pd.read_csv("dataset/upi_dataset.csv")

print(data)
print("\nDataset Information:")
print(data.info())

print("\nFraud Count:")
print(data["fraud"].value_counts())
