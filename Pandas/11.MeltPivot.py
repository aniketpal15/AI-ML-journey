import pandas as pd
df = pd.read_csv("Pandas/employee_data.csv")
print("The real dataFrame ...........................................")
print()
print(df)



# Melt and pivot :..........................................................
print("Melt and pivot :..........................................................................")
     # ==================== MELT, PIVOT & PIVOT_TABLE =====================
# Used to reshape DataFrames between Wide Format and Long Format.
# - Wide format: Many columns side by side (easier for humans/Excel)
# - Long format: Fewer columns, more rows (better for plotting/analysis)
# --------------------------------------------------------------------
#
# 1. .melt() -> WIDE to LONG (Unpivoting)
#    Stacks multiple columns vertically into two columns (var & value).
#    Key Parameters:
#      id_vars    = columns to keep fixed as identifiers
#      value_vars = columns to stack into rows (default: all other cols)
#      var_name   = name for new column holding old headers ("variable")
#      value_name = name for new column holding values ("value")
#    Example:
#      df_long = df_wide.melt(
#          id_vars=["Name", "Age"],
#          value_vars=["Salary", "Bonus"],
#          var_name="Payment_Type",
#          value_name="Amount"
#      )
#
# 2. .pivot() -> LONG to WIDE (Pivoting)
#    Spreads unique values from one column out into separate columns.
#    Key Parameters:
#      index   = column whose unique values become row index
#      columns = column whose unique values become column headers
#      values  = column whose values fill the grid
#    Note: Crashes with ValueError if duplicate (index, columns) exist.
#    Example:
#      df_wide = df_long.pivot(
#          index=["Name", "Age"],
#          columns="Payment_Type",
#          values="Amount"
#      ).reset_index()
#      # Tip: add .rename_axis(None, axis=1) to drop the top-left label
#
# 3. .pivot_table() -> LONG to WIDE (With Aggregation)
#    Same as .pivot(), but handles duplicate entries by aggregating them.
#    Default aggfunc is "mean". Works like an Excel Pivot Table.
#    Example on employee_data.csv:
#      df.pivot_table(
#          index="Department",
#          columns="gender",
#          values="Salary",
#          aggfunc="mean"
#      )
#
# --------------------- QUICK COMPARISON TABLE -----------------------
# Function        | Direction    | Handles Duplicates? | Best For
# ----------------|--------------|---------------------|--------------------------
# .melt()         | Wide -> Long | Yes                 | Plotting & cleaning data
# .pivot()        | Long -> Wide | No (ValueError)     | Unique row/col reshaping
# .pivot_table()  | Long -> Wide | Yes (aggregates)    | Summary tables (Excel)
# ====================================================================

df_melted = df.melt(
    id_vars=["Name", "Department"],
    value_vars=["Age", "Salary"],
    var_name="combo",
    value_name="sales"
)
print(df_melted)
print()

print(df_melted.pivot(
    index=["Name", "Department"],
    columns="combo",
    values="sales"
))