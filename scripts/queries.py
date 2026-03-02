import sqlite3
import pandas as pd

# connect to the database
conn=sqlite3.connect("covid.db")

# query to get top 10 countries by confirmed cases
query1="""
SELECT Country,Confirmed
from covid_data
order by confirmed desc
limit 10
"""
df1=pd.read_sql_query(query1,conn)
print("Top 10 countries by confirmed cases:")
print(df1)

# query to get total confirmed cases by WHO region
query2="""
select who_region, sum(confirmed) as total_confirmed
from covid_data
group by who_region
order by total_confirmed desc
"""
df2=pd.read_sql_query(query2,conn)
print("\n Total confirmed cases by WHO region:")
print(df2)

# top 10 recovered countries
query3="""
select country,recovered
from covid_data
order by recovered desc
limit 10
"""
df3=pd.read_sql_query(query3,conn)
print("\n Top 10 countries by recovered cases:")
print(df3)

# Hieghest death rate
query4="""
select country, Round((deaths/confirmed)*100,2) as death_rate
from covid_data
GROUP BY country
order by death_rate desc
"""
df4=pd.read_sql_query(query4,conn)
print("\n Hieghest death rate by country:")
print(df4)

conn.close()