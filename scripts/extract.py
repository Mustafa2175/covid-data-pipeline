import pandas as pd
df =pd.read_excel('D:/covid-data-pipeline/data/covid.xlsx')
# print(df.head())
# print("\n columns")
# print(df.columns)
df=df[df.columns[0]].str.split(",",expand=True)
df.columns = [
    "Country", "Confirmed", "Deaths", "Recovered", "Active",
    "New_cases", "New_deaths", "New_recovered",
    "Deaths_per_100_cases", "Recovered_per_100_cases",
    "Deaths_per_100_recovered", "Confirmed_last_week",
    "1_week_change", "1_week_percent_increase", "WHO_region"
]
# convert numeric columns to numeric data type
for col in df.columns[1:]:
    df[col]=pd.to_numeric(df[col], errors='coerce')
# print(df.head())
# print("\n Data types:\n", df.dtypes)

