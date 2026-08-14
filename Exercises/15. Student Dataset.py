import numpy as np 

np.set_printoptions(suppress=True, precision=2)
rng = np.random.default_rng()

student_dataset = rng.uniform(low=0, high=10, size=(100, 3))
print(np.round(student_dataset, 2))

avg_students = np.mean(student_dataset, axis=1)
print(avg_students)
print(np.argmax(avg_students) + 1)

avg_subject = np.mean(student_dataset, axis=0)
print(avg_subject)
print(np.argmax(avg_subject) + 1)

print(len(avg_students[avg_students >= 8]))
student_bool = np.any(student_dataset > 5, axis=1) #Return True if there is at least one element in row satisfy the condition

print(np.count_nonzero(student_bool))
# To count True and False values in a NumPy array, the most efficient methods use np.count_nonzero() or np.sum().Because Python treats True as 1 and False as 0, mathematical functions can count them directly.