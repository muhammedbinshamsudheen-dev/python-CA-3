# Muhammed Aman , 12524050
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
PATH = r'D:\PYTHON\jindal_final_BS.csv'
df   = pd.read_csv(PATH, parse_dates=['Year'])
cols = ['FixedAssets','Investments','Borrowings','Reserves','Total Assets']
sns.heatmap(df[cols].corr(), annot=True,cmap='coolwarm', fmt='.2f')
plt.title('Jindal Steel – Correlation Heatmap')
plt.show()
