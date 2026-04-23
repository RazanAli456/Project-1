import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("country_vaccinations.csv")
print(df.isnull().any())
subset = df.iloc[:100]
plt.figure(figsize=(12, 8))
#cbar: Boolean to toggle the colorbar display.
#cmap: Color map (e.g., "viridis", "coolwarm") to map values to colors.
sns.heatmap(subset.isnull() , cbar=False , cmap=("viridis"))
plt.show()
#sns.heatmap(data, *, vmin=None, vmax=None, cmap=None, center=None, annot=None,fmt='.2g', linewidths=0, linecolor='white', cbar=True, square=False,xticklabels='auto', yticklabels='auto', mask=None, ax=None, **kwargs)key Parameters
# Drop completely empty rowsdf = df.dropna(how="all")
df = df.dropna(how="all")
#It uses backward fill (a.k.a. next observation carried backward).Each missing value is replaced with the next non-null value in the column.