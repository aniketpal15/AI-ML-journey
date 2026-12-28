# ==================== CONCATENATION (pd.concat) =====================
# Stacks two or more DataFrames together vertically (rows) or
# horizontally (columns). Does NOT match on a key column like .merge().
#
# Syntax:
#   pd.concat([df1, df2], axis=0, ignore_index=False, join="outer")
#
# Key Parameters:
#   objs         = list of DataFrames/Series to combine: [df1, df2]
#   axis         = 0 (default): stack ROWS vertically (top & bottom)
#                  1: stack COLUMNS horizontally (side by side)
#   ignore_index = True resets row index to 0, 1, 2, ... (recommended
#                  when axis=0 so you don't get duplicate 0, 1, 0, 1)
#   join         = "outer" (default): keep ALL columns/rows (fills NaN)
#                  "inner": keep only COMMON columns/rows
#   keys         = adds a label to remember which DataFrame each row
#                  came from, e.g., keys=["Batch1", "Batch2"]
#
# .concat() vs .merge():
#   pd.concat([df1, df2]) -> Stacks tables by position/axis
#   pd.merge(df1, df2)    -> Joins tables by matching key values (SQL)
# ====================================================================

import pandas as pd
print("==================== Real DataFrames =======================")
print()
print("        ============ Data Frame 1 ============")
df1 = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Alice", "Bob", "Charlie"],
    "Department": ["HR", "IT", "Finance"],
    "Salary": [55000, 72000, 48000]
})
print(df1)
print()
print("        ============ Data Frame 2 ============")
df2 = pd.DataFrame({
    "ID": [4, 5],
    "Name": ["David", "Eva"],
    "Department": ["Marketing", "IT"],
    "Salary": [91000, 65000],
    "Bonus": [8000, 5000]
})
print(df2)
print()
print("==================== CONCATENATION (pd.concat) =====================")
print()
print("     ====== Old data index =======")
print(pd.concat([df1,df2]))
print()
print("     ====== New idx top to last =======")
print(pd.concat([df1,df2],ignore_index=True))
print()
print("     ====== Changing the axis =======")
print(pd.concat([df1,df2],axis=1))