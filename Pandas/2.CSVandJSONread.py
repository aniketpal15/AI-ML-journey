import pandas as pd

# Reading CSV data and convert into DataFrame ..................
print("\nReading CSV data and convert into DataFrame ..................")
df_csv = pd.read_csv("Pandas/employee_data.csv")
print(df_csv)


# Reading JSON data and convert into DataFrame ..................
print("\nReading JSON data and convert into DataFrame ..................")
df_json = pd.read_json("Pandas/employee_data.json")
print(df_json)