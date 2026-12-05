import pandas as pd
df=pd.read_csv('data/raw/transactions.csv')
print(df.describe(include='all').T.to_string())
print('Missing values:\n',df.isna().sum())
print('Fraud rate:',df.label_fraud.mean())
