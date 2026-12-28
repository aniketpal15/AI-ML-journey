import pandas as pd
df = pd.read_csv("Pandas/employee_data.csv")
print("Real data .............................................................................")
print(df)
print()

print(".sort_values() function .................................................................")
df = df.sort_values("Salary")
print(df.reset_index(drop=True)) # it will create a new column name index but it we use df.reset_index(drop=True) 
print()  

# create now csv file and put the dataframe in that..............
    # for csv .....df.to_csv("filename")
    # for json .....df.to_json("filename")
df.to_csv("Pandas/Sorted_emplyee.csv")