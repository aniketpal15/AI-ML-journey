import pandas as pd
rd = pd.read_csv("Pandas/raw_data.csv")
print("\nPrinting all data in the DataFrame.................................")
print(rd)
df = rd.copy()



# Cleaning Data through csv file reading ............................................
print("\nCleaning Data through csv file reading ............................................")

# Step 1: Handeling Missing Values.........
print("\n Step 1: Handeling Missing Values...................")
print(df.isnull())  # return true that section if missing values present (.isnull() or .isnan())
print()
print(df.isnull().sum())    # Returen table where show total no of missing values in each columns 
print()
print(df.dropna())      # only show those row whose all data are present
print()
print(df.dropna(axis = 1))  #only show those column who had no missing values
print()
print(df.fillna("0"))    # Fill the missing values with 0 value 
print()
print(df["name"].fillna("no name"))      # Fill only specific column missing value to required value
print()
print(df.ffill())      # Fill the missing data through forward filling Top to down 
print()
print(df.bfill())    # fill the missing data through downward filling down to up 




# Step 2: Handel Duplicate Value................
print("\n Step 2: Handel Duplicate Value........................")
print(df.duplicated()) # Returens a table true false where shows if duplicate row is present or not for comparing all column
print()
print(df["age"].duplicated()) # Returens a table true false where shows if duplicate row is present or not for comparing specific column
print()
print(df.drop_duplicates()) # Delete the duplicate row for comparing all column data
print()
df.drop_duplicates(inplace=True) # Delete the duplicate row for comparing all column data and also update the main data 
print(df) 
print() 



# Step 3: Handel DataType and Date-Time................
print("\n Step 3: Handel DataType and Date-Time...........................")
print(df.dtypes)  # Return data type of all column
print()
print(df["age"].astype(str))   # Changing the datatype of dataframe
print()
# pd.to_datetime("2026-12-31")     =>   convert string to datetime datatype



# Step 4: Handel String................
print("\n Step 4: Handel String................................................")
print(df["name"].str.upper())   # uppercase making
print()
print(df["name"].str.lower())  #Lowercase making
print()
print(df["name"].str.capitalize())   #capitalize making
print()
print(df["name"].str.strip())    # remove extra space from both side of string
print()
print(df["name"].str.split(" "))  # Split if " " present make it split from there make their list 
print()
print(df["name"].str.contains("John Doe"))     # Return true false if the value is present in that row or not for specific coloumn
print()
print(df["name"].str.contains("john doe",case = False))   # same as previous but the lowercase and uppercase dont care 
print()

