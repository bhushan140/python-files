import csv

with open('students.csv','w') as file:
    writer = csv.writer(file)
    writer.writerow(['name','age','grade'])
    writer.writerow(['bhushan',33,'A'])
    writer.writerow(['arjan',22,'b'])
    writer.writerow(['scott',21,'c'])
    writer.writerow(['bitt',32,'d'])
    writer.writerow(['chin',22,'a'])

with open('students.csv','r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

with open('student.csv','w+') as file:
    writer = csv.writer(file)
    writer.writerows([['name','age','grade'],
                     ['bhushan',22,'A']])
    file.seek(0)
    reader = csv.reader(file)
    for row in reader:
        print(row)

#write a programm to stor emloye number,enploye name,salary and there annual salary

with open('emp.csv','w+') as file:
    write = csv.writer(file)
    write.writerow(['empno','ename','sal','annul sal'])
    num = int(input('enter the number of employees:'))
    for i in range(0,num):
        empno = int(input('enter the emp no:'))
        ename = input('enter the name:')
        sal = int(input('enter the sal:'))
        ann_sal = sal*12
        write.writerow([empno,ename,sal,ann_sal])
    print('succesfull')