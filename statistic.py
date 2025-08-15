import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from scipy import stats
# Creating python List
python_list = [1,2,3,4,5]
print('Type:', type (python_list))
numy_array_from_list2 = np.array(python_list, dtype=float)
print(type(numy_array_from_list2))
print(numy_array_from_list2)

# Creating multidimensional array using numpy
two_dimensional_list = [[0,1,2], [3,4,5], [6,7,8]]
numpy_two_dimensional_list = np.array(two_dimensional_list)
print(type (numpy_two_dimensional_list))
print(numpy_two_dimensional_list)

# Converting numpy array to list
np_list = numy_array_from_list2.tolist()
print("La conversion:",np_list)
print(type(np_list))
# Shape of numpy array
nums = np.array([1, 2, 3, 4, 5])
print("La dimension :",nums.shape)
# Data type of numpy array

int_lists = [-3, -2, -1, 0, 1, 2,3]
int_array = np.array(int_lists)
float_array = np.array(int_lists, dtype=float)
print("float_array:", float_array)

# Size of a numpy array
numpy_array_from_list = np.array([1, 2, 3, 4, 5])
two_dimensional_list = np.array([[0, 1, 2],
[3, 4, 5],
[6, 7, 8]])
print(f"La dimension de two_dimensional_list : {two_dimensional_list.shape}, et le nombre d'éléments est : {two_dimensional_list.size}")

# Mathematical Operation using numpy
print( "La somme :", numpy_array_from_list + 2)
print( "La soustraction :", numpy_array_from_list - 5)
print( "La division :", numpy_array_from_list / 4)
print( "Le moduls :", numpy_array_from_list % 3)
print( "La flot :", numpy_array_from_list // 3)
print( "exponentiel :", numpy_array_from_list ** 2)

# Checking data types
numpy_int_arr = np.array([1,2,3,4])
numpy_float_arr = np.array([1.1, 2.0,3.2])
numpy_bool_arr = np.array([-3, -2, 0, 1,2,3], dtype='bool')
print(numpy_int_arr.dtype)
print(numpy_float_arr.dtype)
print(numpy_bool_arr.dtype)

#Getting items from a numpy array
firt_row = two_dimensional_list[0]
print("La premiere ligne :", firt_row)
first_column= two_dimensional_list[:,0]
print("La première colone :",first_column) 
# numpy.zeros(shape, dtype=float, order='C')
numpy_zeroes = np.zeros((3,3),dtype=int,order='C')
print(numpy_zeroes)
numpy_ones = np.ones((3,3),dtype=int,order='C')
print(numpy_ones*2)
first_shape = np.array([(1,2,3), (4,5,6)])
print(first_shape)
reshaped = first_shape.reshape(3,2)
print("Chage of dimensison",reshaped)
flattened = reshaped.flatten()
print("flattened :",flattened)
np_list_one = np.array([1,2,3])
np_list_two = np.array([4,5,6])
print(np_list_one + np_list_two)
print('Horizontal Append:', np.hstack((np_list_one, np_list_two)))

# Generating Random Numbers
# Generate a random float number
random_float = np.random.random()
print("Un nombre décimal :",random_float)
random_int = np.random.randint(0, 11)
print ( "Affichons un entier :",random_int)

# Generationg random numbers
# np.random.normal(mu, sigma, size)
normal_array = np.random.normal(79, 15, 80)
#print(normal_array)
sns.set()
plt.hist(normal_array, color="grey", bins=50)
# plt.show()

four_by_four_matrix = np.matrix(np.ones((4,4), dtype=float))
np.asarray(four_by_four_matrix)[2] = 2
print("La matrice carrée est :",four_by_four_matrix)
lst = range(0, 11, 2)
for i in lst:
    print(i)

even_numbers = np.arange(2, 20, 2)
odd_numbers = np.arange(1, 20, 2)
print("even_numbers :", even_numbers)
print ("Nombres impaires :",odd_numbers)

# Creating sequence of numbers using linspace
tble = np.linspace(1.0, 5.0, 10)

print(tble)
log_tble = np.logspace(2, 4.0, 4)
print(log_tble)
# NumPy Statistical Functions with Example
np_normal_dis = np.random.normal(5, 0.5, 100)
## min, max, mean, median, sd
print('min: ', np.min(np_normal_dis))
print('max: ', np.max(np_normal_dis))
print('mean: ', np.mean(np_normal_dis))
print('median: ', np.median(np_normal_dis))
print('mode: ', stats.mode(np_normal_dis))
print('sd: ', np.std(np_normal_dis))
plt.hist(np_normal_dis, color="red", bins=21)
plt.title("Ditribution Gaussiennes", fontsize=14, fontweight='bold')

plt.show()

Z = np.zeros((8,8))
Z[1::2,::2] = 1
Z[::2,1::2] = 1
new_list = [ x + 2 for x in range(0, 11)]
print(new_list)
print(np.random.choice(['a', 'e', 'i', 'o', 'u'], size=10))

############################
print('Column with minimum: ',
np.amin(two_dimensional_list,axis=0))
print('Column with maximum: ', np.amax(two_dimensional_list,axis=0))

print('=== Row ==')
print('Row with minimum: ', np.amin(two_dimensional_list,axis=1))
print('Row with maximum: ', np.amax(two_dimensional_list,axis=1))

# We use linear equation for quantities which have linear relationship. Let's see the
temp = np.array([1,2,3,4,5])
pressure = temp * 2 + 5

plt.plot(temp,pressure, color='teal', marker='o', linestyle='-', linewidth=2)
plt.xlabel('Temperature in C°',fontsize=16, fontweight='bold')
plt.ylabel('Pressure in atm',fontsize=16, fontweight='bold')
plt.title('Temperature vs Pressure',fontsize=16, fontweight='bold')
plt.xticks(np.arange(0, 6, step=0.5))
# Grille et légende
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(loc='upper right')
plt.show()