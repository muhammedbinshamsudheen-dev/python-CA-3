# Muhammed Aman , 12524050
import pandas as pd
import matplotlib.pyplot as plt
PATH = r'D:\PYTHON\jindal_final_BS.csv'
df   = pd.read_csv(PATH, parse_dates=['Year'])
latest = df.iloc[-1]
labels = ['FixedAssets','CWIP','Investments','Other Assets']
values = [latest[l] for l in labels]
plt.pie(values, labels=labels,autopct='%1.1f%%', startangle=140)
plt.title(f'Asset Mix – {latest["Year"].year}')
plt.show()