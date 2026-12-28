import pandas as pd
df = pd.read_csv("Pandas/employee_data.csv")
print("Real data .............................................................................")
print(df)
print()

# Transforming Data (Featured Engineering)........................................
print("Transforming Data (Featured Engineering).......................................................")
print()


print(".apply() function ..............")
# Scope: Both a single column (Series) and an entire table (DataFrame).
# .apply(function) it will triverse whole Series or dataframe and perform a function written in the apply
#def cal_tax(x):
#    if x>=50000:
#       return "20%"
#    else:
#        return "10%"
# if lamda function is not written write apply(cal_tax)
df["tax"] = df["Salary"].apply(lambda x: "20%" if x>=50000 else "10%")  
print(df)  
print()




print(".map() function ..............")
# Scope: Single column (Series) only.   .map fuction triverse one by one for only 1 series 
gender_map = {
    "Male" :"M",
    "Female" : "F"
}
df["gender"]=df["gender"].map(gender_map)
print(df)  
print()




print(".assign() function ..............")
# Scope: DataFrame level only. 
# Core Purpose: Creating new columns or overwriting existing ones without mutating the original table.
df = df.assign(increment = df["Salary"]*0.2)
print(df)
print()





print(".replace() function ..............")
# Replaces specific values in a Series or across the whole DataFrame. 
# Unlike .map(), any value you don't mention is left completely unchanged instead of turning into NaN.
print()
print("# For only 1 value change in series .............")
df["gender"] = df["gender"].replace("F","Female") # For only 1 value change in series .............
print(df)
print()




print("# For many value change in whole dataframe .................")
df = df.replace({                       # For many value change in whole dataframe .................
    "HR": "Human Resources",
    "IT": "Information Technology",
    "M": "Male",
    "F": "Female"
})
print(df)
print()




print(".rename(columns = {old:new}) function .............................................................")
# Changes the names of columns or row index labels—not the data inside the cells.
print(df.rename(columns = {"Salary":"Income"}))  # For row name change write "columns" to "index"
print()





print(".sort_values() function .................................................................")
print()
# Reorders the entire DataFrame based on the values inside one or more columns.
print("#   Sorting based on 1 coloumn...........")
print(df.sort_values("Salary"))
print()
print("#   Sorting based on many coloumn...........")
print(df.sort_values(["Salary","Age"]))
print()



print(".sort_index() function .................................................................")
# Reorders the DataFrame based on the row index labels (0, 1, 2, ... or custom index) or column names, rather than the cell values.
df= df.sort_values("Salary")
print(df.sort_index())
print()


print(".reset_index() function .................................................................")
# After filtering, dropping duplicates, or sorting, your row index numbers get scrambled (e.g., 5, 2, 9, 0).
# .reset_index() resets them cleanly back to 0, 1, 2, 3, ....
df= df.sort_values("Salary")
print(df.reset_index(drop=True)) # it will create a new column name index but it we use df.reset_index(drop=True) 
print()                          # then no new index column will create it just make changes in real data frame




print(".rank() function .................................................................")
# Calculates the rank (1.0, 2.0, 3.0, ...) of each value in a column or DataFrame without reordering the rows.
# ascending=True (smallest = rank 1) or ascending=False (largest = rank 1).
# method: How to handle ties (two people with the exact same Salary):
    # "average" (default): Splits the rank (e.g., two people tied for 2nd both get 2.5).
    # "min": Both get 2, next rank jumps to 4.
    # "max": Both get 3, next rank jumps to 4.
    # "dense": Both get 2, next rank is 3 (no gaps).
    # "first": Breaks ties based on which row appears first.

df["Rank"] = df["Salary"].rank(ascending=True,method = "dense")   
print(df)
print()