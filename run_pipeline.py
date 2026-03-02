import sys
sys.path.append("scripts")
from scripts.transform import transform_data


# run transform
df=transform_data()
# to csv
df.to_csv("data/covid_cleaned.csv",index=False)
import sqlite3
# connect to db
conn=sqlite3.connect("data/covid.db")

# load
df.to_sql("covid_data",conn,if_exists="replace",index=False)


conn.close()
print("Pipeline executed successfully!")