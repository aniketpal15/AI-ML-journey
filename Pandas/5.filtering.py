import pandas as pd
df = pd.read_json("Pandas/employee_data.json").copy()
print("\nPrinting all data in the DataFrame.................................")
print(df)


# Filtering data from the DataFrame....................................
print("\nFiltering data from the DataFrame....................................")
print(df[(df["Age"]>35) & (df["ID"]>4)])  # Showing all coloumn data
print()
print(df[(df["Age"]>35) & (df["ID"]>4)][["Name","Age"]])    # Showing Name and Age coloumn data
print()


# Filtering through query()...................................
print("\nFiltering through query()......................................................")
T_Age = 35
T_id = 4
print(df.query("Age > @T_Age & ID > @T_id"))  # '@' is used for identifying variable in .query()
print()
print(df.query("Age >@T_Age & ID > @T_id")[["Name","Age"]])
