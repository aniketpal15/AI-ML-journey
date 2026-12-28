import pandas as pd
# ==================== MERGING & JOINING (.merge) ====================
# Combines two DataFrames side-by-side using a common key column
# (same concept as SQL JOINs).
#
# Syntax:
#   pd.merge(df1, df2, on="key_col", how="inner")
#
# Key Parameters:
#   on       = common column name present in BOTH DataFrames
#   left_on  = key column name in left DataFrame (if names differ)
#   right_on = key column name in right DataFrame (if names differ)
#   how      = type of join ("inner", "left", "right", "outer")
#
# --------------------- JOIN TYPES (`how=...`) -----------------------
# how value | What rows are kept
# ----------|---------------------------------------------------------
# "inner"   | Only rows where the key exists in BOTH DataFrames (default)
# "left"    | ALL rows from left df + matching rows from right df (else NaN)
# "right"   | ALL rows from right df + matching rows from left df (else NaN)
# "outer"   | ALL rows from BOTH DataFrames (fills missing with NaN)
# ====================================================================
print("==================== Real DataFrames =======================")
print()
print("        ============ Data Frame 1 ============")
df1 = pd.DataFrame({
    "ID": [1, 2, 3, 4],
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Department": ["HR", "IT", "Finance", "Marketing"]
})
print(df1)
print()
print("        ============ Data Frame 2 ============")
df2 = pd.DataFrame({
    "ID": [2, 3, 5],
    "Bonus": [5000, 3500, 4000]
})
print(df2)
print()

print("==================== MERGING & JOINING (.merge) ====================")
print()
print(pd.merge(df1,df2,on="ID",how="outer"))
