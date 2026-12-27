import numpy as np


first_array = np.array([[1,5,6],[4,6,9]])
filtered_array = first_array[first_array <= 5]
where_array = np.where(first_array <= 5, first_array, -1)
# print(where_array)
# print(np.random.randint(1, 100, size=(3,4)))
concat_array = np.concatenate((first_array, where_array))
# print(first_array)
# print(filtered_array)
# print(where_array)
# print(concat_array)

# first_array.reshape(3,4)
# print(concat_array)


print(np.mea(first_array, axis=1))