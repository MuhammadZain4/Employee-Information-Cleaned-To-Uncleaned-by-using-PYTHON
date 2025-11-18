
import pandas as pd

df = pd.read_csv('/mnt/data/employeeinfo_2000.csv')

print(df.head())
print(df.tail())
print(df.info())
print(df.describe())

print(df.isnull().sum())
df.fillna(df.mean(numeric_only=True), inplace=True)
df.fillna(df.mode().iloc[0], inplace=True)

df.drop_duplicates(inplace=True)

df['Age'] = df['Age'].astype(float)

df.rename(columns={'Name': 'Employee_Name', 'Gender': 'Employee_Gender'}, inplace=True)

df['Salary'] = df['Salary'].apply(lambda x: x * 1.1 if x > 50000 else x)

df['Employee_Gender'] = pd.factorize(df['Employee_Gender'])[0]
df['Department'] = pd.factorize(df['Department'])[0]

df[['Age', 'Salary']] = df[['Age', 'Salary']].apply(lambda x: (x - x.min()) / (x.max() - x.min()))

df.to_csv('/mnt/data/employeeinfo_cleaned.csv', index=False)
