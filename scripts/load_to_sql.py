import pandas as pd
from sqlalchemy import create_engine

# read the cleaned csv file
df = pd.read_csv("data/processed/cleaned_sales.csv")

# Create connection to mysql
engine = create_engine(
    "mysql+pymysql://root:Fizzmysql001@localhost:3306/sales_db"
)

#load the data into mysql
df.to_sql(
    name="sales",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data loaded successfully into mysql")