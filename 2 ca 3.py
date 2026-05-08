# Muhammed Aman , 12524050
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
PATH = r"D:\PYTHON\jindal_final_BS.csv"
df   = pd.read_csv(PATH, parse_dates=['Year'])
sns.regplot(x='Borrowings', y='Total Assets',data=df, color='teal')
plt.title('Borrowings vs Total Assets')
plt.xlabel('Borrowings (₹ Cr)')
plt.ylabel('Total Assets (₹ Cr)')
plt.show()
