# 2. Student Result Management System
# Beginner
# Concepts: Conditions, loops, functions
# Requirements
# •	Input marks for five subjects.
# •	Calculate total, percentage, and grade.
# •	Check whether the student passed or failed.
# •	Validate that each mark is between 0 and 100.
# •	Create functions such as calculate_total(), calculate_percentage(), and calculate_grade().
# Bonus: Accept results for multiple students and calculate the class average.

def calculate_total(Physics, Maths, Science, Computer, chemistry):
    return Physics + Maths + Science + Computer + chemistry

def calculate_percentage(total):
    return (total / 500) * 100

def calculate_grade(percentage):
    if percentage >= 90:
        return 'A+'
    elif percentage >= 80:
        return 'A'
    elif percentage >= 75:
        return 'B'
    elif percentage >= 50:
        return 'C'
    elif percentage >= 35:
        return 'D'
    else:
        return 'F'

def check_result(marks):
    for mark in marks:
        if mark < 35:
            return 'Fail'
        return 'Pass'

subjects = ['Physics', 'Maths', 'Science', 'Computer', 'Chemistry']
student = []

n = int(input('Enter the number of students: '))

for i in range(n):
    print('\nStudent', i + 1)

name = input('Enter student name: ')
marks = []

for subject in subjects:
    while True:
        mark = int(input('Enter marks for ' + subject + ': '))

        if mark >= 0 and mark <= 100:
            marks.append(mark)
            break
        else:
            print('Invalid marks! Enter between 0 and 100.')

total = calculate_total(
    marks[0], marks[1], marks[2], marks[3], marks[4]
)

percentage = calculate_percentage(total)
grade = calculate_grade(percentage)
result = check_result(marks)

print('\n--------- Student Result ----------')
print('Name:', name)
print('Total:', total, '/500')
print('Percentage:', round(percentage, 2), '%')
print('Grade:', grade)
print('Result:', result)

student.append(percentage)


if n > 0:
    class_total = 0


    for percentage in student:
        class_total = class_total + percentage

    class_average = class_total / n

    print('\n--------- Class Summary ----------')
    print('Total Students:', n)
    print('Class Average:', round(class_average, 2), '%')


else:
    print('Please enter at least one student.')


    

