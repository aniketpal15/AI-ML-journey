import pandas as pd
df = pd.read_json("Pandas/employee_data.json").copy()
print("\nReal Data...............")
print(df)

# DataFrame methods .............
print("\nDataframe Methods...............\n")

print("\nPrint starting 3 rows all column data:......")
print(df.head(3))

print("\nPrint last 2 rows all column data:......")
print(df.tail(2))

print("\nPrint any random 4 sample data:........")
print(df.sample(4))

print("\nPrint Data summery of the DataFrame:...........")
print(df.info())

print("\nPrint the shape(row,column) of the DataFrame:............")
print(df.shape)

print("\nPrint information of the DataFrame:...........")
print(df.describe())

print("\nPrint all columns of the DataFrame:..........")
print(df.columns)

print("\nPrint Unique rows:..........")
print(df.nunique())