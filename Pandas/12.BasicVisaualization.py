# ================= PANDAS VISUALIZATION (.hist & .plot) =================
# Pandas uses Matplotlib under the hood to draw charts.
# Setup (one-time): pip install matplotlib
# In .py scripts, always import matplotlib.pyplot as plt and end with plt.show()
# so the chart window pops up. (In .ipynb Jupyter notebooks it shows automatically.)
# ------------------------------------------------------------------------
#
# 1. .hist() -> Histogram (Distribution of numeric data)
#    Splits numbers into ranges ("bins") and shows how many values fall in each.
#    Key Parameters:
#      bins    = number of bars/buckets (default: 10)
#      figsize = (width, height) in inches
#      grid    = True/False to show background gridlines
#      color   = bar color (e.g., "skyblue", "green")
#    Examples:
#      df["Salary"].hist(bins=5)            # Histogram for one column
#      df.hist(figsize=(8, 4))              # Histograms for all numeric columns
#      plt.show()
#
# 2. .plot() -> General Plotting Method
#    Draws many different chart types using the `kind` parameter.
#    Key Parameters:
#      kind    = type of chart (default: "line")
#      x, y    = column names for horizontal (x) and vertical (y) axes
#      title   = chart title text
#      figsize = (width, height) in inches
#      color   = color of line/bars
#      grid    = True/False background grid
#      legend  = True/False show legend
#    Example:
#      df.plot(kind="scatter", x="Age", y="Salary", title="Age vs Salary")
#      plt.show()
#
# 3. `kind` VALUES INSIDE .plot(kind=...)
# ----------------|-----------------------------------|-------------------------------------------------------
# kind value      | What it shows                     | Example on employee_data.csv
# ----------------|-----------------------------------|-------------------------------------------------------
# "line" (default)| Connects data points with a line  | df["Salary"].plot(kind="line")
# "bar"           | Vertical bar chart                | df.groupby("Department")["Salary"].mean().plot(kind="bar")
# "barh"          | Horizontal bar chart              | df.groupby("Department")["Salary"].mean().plot(kind="barh")
# "hist"          | Histogram (same as .hist())       | df["Salary"].plot(kind="hist", bins=5)
# "box"           | Box plot (spread & outliers)      | df["Salary"].plot(kind="box")
# "kde"/"density" | Smooth distribution curve         | df["Salary"].plot(kind="kde")
# "area"          | Filled line chart (stacked)       | df[["Age", "Salary"]].plot(kind="area")
# "pie"           | Pie chart (needs 1 Series/counts) | df["Department"].value_counts().plot(kind="pie")
# "scatter"       | Dots comparing 2 numeric columns  | df.plot(kind="scatter", x="Age", y="Salary")
# "hexbin"        | 2D hexagonal density (big data)   | df.plot(kind="hexbin", x="Age", y="Salary", gridsize=10)
# ----------------|-----------------------------------|-------------------------------------------------------
#
# 4. ESSENTIAL plt HELPER FUNCTIONS (with matplotlib.pyplot as plt)
#      plt.title("My Chart")       # Add a title
#      plt.xlabel("X Label")       # Label the x-axis
#      plt.ylabel("Y Label")       # Label the y-axis
#      plt.savefig("chart.png")    # Save chart to an image file instead of pop-up
#      plt.show()                  # Display the chart window
# ========================================================================
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Pandas/employee_data.csv")
print("======================== Real Data =====================")
print(df)
print()

print("================= PANDAS VISUALIZATION (.hist & .plot) =================")
df["Salary"].hist()
plt.show()

df.plot(kind="bar",x="Age",y="Salary")
plt.show()

df.sort_values("Age").plot(kind="line",x="Age",y="Salary")
plt.show()