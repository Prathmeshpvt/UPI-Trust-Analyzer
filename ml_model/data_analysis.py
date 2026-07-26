import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Project root path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset path
csv_path = os.path.join(BASE_DIR, "dataset", "upi_dataset.csv")

print("Dataset Path:", csv_path)

# Load dataset
data = pd.read_csv(csv_path)

print(data.head())

# Fraud Count
print("\nFraud Distribution:")
print(data["fraud"].value_counts())

# Graph 1
plt.figure(figsize=(6,4))
sns.countplot(x="fraud", data=data)
plt.title("Fraud vs Safe Websites")
plt.show()