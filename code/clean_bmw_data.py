import pandas as pd

df = pd.read_csv('raw_dataset/BMW_Car_Sales_Classification.csv')


df.drop_duplicates(inplace=True)


df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')


print("Missing values:\n", df.isnull().sum())


cat_cols = ['model', 'region', 'color', 'fuel_type', 'transmission', 'sales_classification']
for col in cat_cols:
    df[col] = df[col].str.strip().str.title()


print("\nData types:\n", df.dtypes)


df.to_csv('cleaned_dataset/Cleaned_BMW_Car_Sales.csv', index=False)

print("\n Cleaned dataset saved as 'Cleaned_BMW_Car_Sales.csv'")
