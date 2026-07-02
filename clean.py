import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("cleaned_data.csv", sep="\t")

df.columns = df.columns.str.strip()

print(df.columns)

plt.hist(df["Income"], bins=20)   

plt.title("Income Distribution")
plt.show()