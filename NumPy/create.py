#create numpy array...........
import numpy as np

print("Normal......")
arr1 = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(arr1)

print("Zeros......")
arr2 = np.zeros((3,5))
print(arr2)

print("Full......")
arr3 = np.full((3,4),10)
print(arr3)

print("Identity Matrix......")
arr4 = np.eye(4)
print(arr4)

print("Arrange......")
arr5 = np.arange(1,10,1)
print(arr5)

print("Arrange......")
arr6 = np.linspace(0,100,3)
print(arr6)