# Name: vishjeet kumar
# Roll Number: RU-25-10756
# Unit: 1 | Question: 1.3
students = ()
n = int(input('Number of students: '))
if n <= 0:
    print('Enter a positive number of students.')
    raise SystemExit
for i in range(n):
    roll = input('Roll number: ')
    name = input('Name: ')
    while True:
        try:
            marks = tuple(map(float, input('Enter 4 marks: ').split()))
            if len(marks) == 4 and all(0 <= m <= 100 for m in marks):
                break
        except ValueError:
            pass
        print('Enter exactly 4 marks between 0 and 100.')
    students += ((roll, name, marks),)
for roll, name, marks in students:
    total = sum(marks)
    p = total / 4
    grade = 'A' if p >= 90 else 'B' if p >= 75 else 'C' if p >= 60 else 'D' if p >= 40 else 'F'
    print(f'{roll} {name}: Total={total:g}, Percentage={p:.2f}%, Grade={grade}')
ranked = sorted(students, key=lambda s: sum(s[2]), reverse=True)
print('Topper:', ranked[0][1])
print('Lowest scorer:', ranked[-1][1])
for i in range(4):
    print(f'Subject {i+1} average: {sum(s[2][i] for s in students)/n:.2f}')
print('Passed all subjects:', sum(all(m >= 40 for m in s[2]) for s in students))
print('Ranked names:', tuple(s[1] for s in ranked))
