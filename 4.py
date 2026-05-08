# Muhammed Aman , 12524050
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
PATH = r'D:\PYTHON\jindal_final_BS.csv'
df   = pd.read_csv(PATH, parse_dates=['Year'])
cols = ['FixedAssets', 'Investments']
df_m = df[cols].melt(var_name='Type', value_name='Value')
sns.boxplot(x='Type', y='Value',data=df_m, palette='Set2')
plt.title('FixedAssets vs Investments')
plt.show()
