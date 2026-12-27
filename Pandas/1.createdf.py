import pandas as pd
import numpy as np

# Create DataFrame through dictionary list.................
print("\nCreate DataFrame through dictionary list.................")

py_data = {
    "Name":["Adam","Aniket","eve"],
    "Age" :[24,20,23],
    "Gender":["male","male","female"]
}
df1 = pd.DataFrame(py_data)
print(df1)




# Create DataFrame through list of list.......................
print("\nCreate DataFrame through list of list.......................")

col_name = ["Name","clg","place"]
data1 = [["Aniket","UEM","SaltLake"],["Riju","Techno","NewTown"],["Srija","SNU","NewTown"]]
df2 = pd.DataFrame(data1,columns= col_name)
print(df2)





# Create DataFrame through Numpy Array.................
print("\nCreate DataFrame through Numpy Array.................")

col = ["A","B","C"]
data2 = [[1,2,3],[4,5,6],[7,8,9]]
np_data = np.array(data2)
df3 = pd.DataFrame(data2,columns = col)
print(df3)

