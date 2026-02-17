

grades = [85, 90, 78, 92, 88]

backup=grades.copy()
grades.clear()

print("grades:",grades)
print("backup:",backup)

new_list=backup+([100,95])
print("with+:",new_list)

backup.extend([100,95])
print("with extend:",backup)
