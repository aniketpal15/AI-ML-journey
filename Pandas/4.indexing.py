import pandas as pd
df = pd.read_json("Pandas/employee_data.json").copy()
print("\nPrinting all data in the DataFrame.................................")
print(df)

# Indexing and Selecting Data from DataFrame........................
print("\nIndexing and selecting Data from DataFrame:............................")

# Through column........
print("\n# Through column........")
print(df["Name"])
print()
print(df[["Name","Department"]])

# Through Rows.........
print("\n# Through Rows.................................................................")
# through index
print(df.iloc[3]) 
print()
print(df.iloc[2:6])
print()

# through label
print(df.loc[3]) 
print()
print(df.loc[2:6])
print()


# Through Row and Coloumn ..............................................
print("\n# Through Row and Coloumn .......................................................................")
# through index
print(df.iloc[0,1])            # Both the row and coloum should be represent as index not the name 
print()
print(df.iloc[2:4,[1,3]])
print()

# through label
print(df.loc[0,"Name"])
print()
print(df.loc[2:4,["Name","Department"]])
print()


# Through Single Scaler Value.........
print("\n# Through Single Scaler Value.................................................................")
# through index
print(df.iat[0,3])
# through label
print(df.at[2,"Name"])