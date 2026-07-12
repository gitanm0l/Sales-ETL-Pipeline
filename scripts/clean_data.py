import pandas as pd

#read the dataset
df = pd.read_csv("data/raw/sales.csv")

#check duplicate rows
duplicates = df.duplicated().sum()
print(f"duplicate rows found: {duplicates}")

#remove the duplicates
df = df.drop_duplicates()
print(f"Rows after cleaning:, {len(df)}")

#rename columns , sql freendly names
df.columns = (
    df.columns
      .str.lower()
      .str.replace(" ", "_")
      .str.replace("-", "_")
)

print("\nNew Column Names:")
print(df.columns)

#save cleaned data
df.to_csv("data/cleaned_sales.csv", index=False)

print("\nCleaned dataset saved successfull")
print("Shape after cleaning:", df.shape)