#NumPy(Numerical Python) is a fundamental library for Python numerical computing. 
#It provides efficient multi-dimensional array objects
# and various mathematical functions for handling large datasets making 
# it a critical tool for professionals in fields that require heavy computation.
import numpy as np

# Creating a 1D array
x = np.array([1, 2, 3])

# Creating a 2D array
y = np.array([[1, 2], [3, 4]])

# Creating a 3D array
z = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

print(x)
print(y)
print(z)

#program2 using numpy fuction NumPy provides 
# convenient methods to create arrays 
# initialized with specific values like zeros and ones

a1_zeros = np.zeros((3, 3))
a2_ones = np.ones((2, 2))
a3_range = np.arange(0, 10, 2)

print(a1_zeros)
print(a2_ones)
print(a3_range)

#indexing array  
# Create a 1D array
arr1d = np.array([10, 20, 30, 40, 50])

# Single element access
print("Single element access:", arr1d[2])   #displays element at 2 index thats 30

# Negative indexing
print("Negative indexing:", arr1d[-1])     #displays element from ending first is -1 thats 50

# Create a 2D array
arr2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# Multidimensional array access
print("Multidimensional array access:", arr2d[1, 0])  #displays addition [ 5 7 9]


#nupy calculation 

x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

# Addition
add = x + y                                        #dispalys addition [5 7 9]
print("Addition:",add)

# Subtraction
subtract = x - y                                  #dispalys substraction [-3 -3 -3]
print("substration:",subtract)

# Multiplication
multiply = x * y                                  #dispalys Multiplication [4 10 18]
print("multiplication:",multiply)

# Division
divide = x / y                                    #dispalys Division [0.25 0.4 0.5]
print("division:", divide)


#array addition 
# Two example arrays
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

# Applying a binary operation: addition
result = np.add(arr1, arr2)                                

print("Array 1:", arr1)
print("Array 2:", arr2)
print("Addition Result:", result)                              #addition displays o/p [5 7 9]


#NumPy provides familiar mathematical functions such as sin, cos, exp

# create an array of sine values
a = np.array([0, np.pi/2, np.pi])
print ("Sine values of array elements:", np.sin(a))

# exponential values
a = np.array([0, 1, 2, 3])
print ("Exponent of array elements:", np.exp(a))

# square root of array values
print ("Square root of array elements:", np.sqrt(a))


#NumPy Sorting Arrays 

# set alias names for dtypes
dtypes = [('name', 'S10'), ('grad_year', int), ('cgpa', float)]

# Values to be put in array
values = [('Hrithik', 2009, 8.5), ('Ajay', 2008, 8.7), 
           ('Pankaj', 2008, 7.9), ('Aakash', 2009, 9.0)]
           
# Creating array
arr = np.array(values, dtype = dtypes)
print ("\nArray sorted by names:\n",
            np.sort(arr, order = 'name'))
            
print ("Array sorted by graduation year and then cgpa:\n",
                np.sort(arr, order = ['grad_year', 'cgpa']))


