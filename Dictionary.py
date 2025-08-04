# Task 1: Create a Dictionary of Student Marks
s_marks = {"Alice": 85,"Bobby": 92,"Diya": 95,"Elisa": 67}
s_name = input("Enter the student's name: ")
try:
    marks = s_marks[s_name]
    a = " {}'s marks: {}".format(s_name,marks)
    print(a)
except KeyError:
    print("Student not found.")

print()

#Task 2: Demonstrate List Slicing
l=[1,2,3,4,5,6,7,8,9,10]
print("original_list:",l)
print("Extracted first five elements:",l[0:5])
print("Reversed extracted elements:",l[4::-1])















