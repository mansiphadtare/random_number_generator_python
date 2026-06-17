import numpy as np
import random

array = np.random.randint(1, 100, size=20)

#Maximum value in the array
max_value = np.max(array)

#Minimum value in the array
min_value = np.min(array)

#Mean value of the array
mean_value = np.mean(array)

print("Random Array:", array)
print("Maximum Value:", max_value)
print("Minimum Value:", min_value)
print("Mean Value:", mean_value)

