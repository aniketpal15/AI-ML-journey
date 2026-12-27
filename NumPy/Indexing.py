import numpy as np

print("Normal......")
arr = np.array([[1,2,3,10],[4,5,6,20],[7,8,9,30]])
print(arr)



print("\nAcces the 2,3 element ..........")
print(arr[(2,3)])

print("\nAcces the (1,2) (0,1) (2,2) element ..........")
print(arr[[1, 0, 2], [2, 1, 2]])

print("\nAccessing through condition........")
print(arr[arr>=10])