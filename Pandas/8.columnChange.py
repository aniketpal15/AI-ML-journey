import pandas as pd
df = pd.read_csv("Pandas/employee_data.csv").copy()
print("Printing the real data .....................................................................")
print(df)
print()


# Changing the column and set the salary column at the last......................
print("Changing the column and set the salary column at the last......................")

print("    # print old columns............")
print(df.columns) # all columns
print()

print("    # print new columns............")
new_col = [col for col in df.columns if col != "Salary"] + ["Salary"]
print(new_col)
print()

print("    # print new column dataframe............")
df = df[new_col]
print(df)







# Changing the column and set the gender column at next to age .................................................
print("Changing the column and set the gender column at next to age ......................")


print("    # print old columns............")
print(df.columns) # all columns
print()

print("    # print new columns............")
new_col = []
for col in df.columns:
    if(col == "Age"):
        new_col.append("Age")
        new_col.append("gender")
        continue
    elif(col == "gender"):
        continue
    new_col.append(col)
print(new_col)

print("    # print new column dataframe............")
df = df[new_col]
print(df)
