# Muhammed Aman , 12524050
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
PATH = r'D:\PYTHON\jindal_final_BS.csv'
df   = pd.read_csv(PATH, parse_dates=['Year'])
df['TAD'] = df['TAD'].astype(str)
sns.lmplot(x='Borrowings',y='Total Liabilities',data=df, hue='TAD',palette='Set1')
plt.title('Borrowings vs Liabilities by TAD')
plt.show()
