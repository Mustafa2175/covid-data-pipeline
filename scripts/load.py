import sqlite3
from transform import transform_data
df=transform_data()
# connect to sql 
conn=sqlite3.connect("covid.db")
# load data into table
df.to_sql("covid_data",conn,if_exists="replace",index=False)

conn.close()
print("Data loaded successfully into covid.db")