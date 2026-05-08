# Muhammed Aman , 12524050
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
PATH = r'D:\PYTHON\jindal_final_BS.csv'
df   = pd.read_csv(PATH, parse_dates=['Year'])
x = np.arange(len(df))
plt.bar(x - 0.2, df['Equity Capital'],width=0.4, label='Equity')
plt.bar(x + 0.2, df['Reserves'],width=0.4, label='Reserves')
plt.xticks(x, df['Year'].dt.year, rotation=45)
plt.title('Equity Capital vs Reserves')
plt.legend(); plt.tight_layout()
plt.show()
