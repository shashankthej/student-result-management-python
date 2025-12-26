name=input('enter student name')
no_subs=int(input('enter no of subjects'))
subjects=[]
marks=[]

for i in range(no_subs):
    sub_names=input('enter ssubjects name')
    scores=int(input('enter subject marks'))
    subjects.append(sub_names)
    marks.append(scores)

print('------student report card-------')
print('\nstudent name:',name)
print('\nnumber of subjects:',no_subs)
print('\n-------marks scored in each subject-------')

for i in range(no_subs):
    print(subjects[i],':',marks[i])

total=sum(marks)
avg=total/no_subs

print('\n total marks: ',total)
print('\n average marks: ',avg)

if avg>=40:
    print('result: PASS')
else:
    print('result: FAIL')