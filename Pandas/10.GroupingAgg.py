import pandas as pd
df = pd.read_csv("Pandas/employee_data.csv")
print("The real dataFrame ...........................................")
print()
print(df)


# Grouping and aggregation of data ..........................................................
print("Grouping and aggregation of data ................................................................")
# When you run df.groupby("Department"), pandas does not calculate anything yet. 
# It creates a lazy DataFrameGroupBy object—basically an internal map that records which row index belongs to which group.

# ==================== CORE AGGREGATION FUNCTIONS ====================
# Function        | What it calculates                                 | Example on employee_data.csv
# ----------------|----------------------------------------------------|----------------------------------------------------
# .mean()         | Average value (ignores NaN)                        | df.groupby("Department")["Salary"].mean()
# .sum()          | Total sum of values                                | df.groupby("Department")["Salary"].sum()
# .max()          | Highest value in each group                        | df.groupby("Department")["Salary"].max()
# .min()          | Lowest value in each group                         | df.groupby("Department")["Salary"].min()
# .count()        | Number of non-missing (non-NaN) values             | df.groupby("Department")["Name"].count()
# .size()         | Total number of rows (includes NaN)                | df.groupby("Department").size()
# .median()       | Middle value (better when outliers exist)          | df.groupby("Department")["Salary"].median()
# .std() / .var() | Standard deviation / variance (spread of data)     | df.groupby("Department")["Salary"].std()
# .nunique()      | Count of unique/distinct values                    | df.groupby("Department")["Age"].nunique()
# .first()/.last()| First or last row/value inside each group          | df.groupby("Department")["Name"].first()
# ====================================================================
print(df.groupby("Department")["Salary"].mean())
print()
print(df.groupby("Department")["Salary"].agg(["min","max","count","sum","size","mean"]))
print()
print(df.groupby("Department").agg({
    "Salary":["mean","max","sum"],
    "Age":["min","mean"],
    "ID":"count"

}))