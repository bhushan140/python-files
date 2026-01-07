class employee:
    def __init__(self, empno, ename):
        self.empno = empno
        self.ename = ename
    def display(self):
        print(f'employe_name:{self.ename}')
        print(f'employe_id:{self.empno}')

class salary(employee):   #single level inheritance
    def __init__(self, empno, ename,salary):
        super().__init__(empno, ename)
        self.salary = salary
    def curr_salary(self):
        print(f'current_salary:{self.salary}')

class job(salary):   #multilevel inheritance
    def __init__(self, empno, ename, salary,job):
        super().__init__(empno, ename, salary)
        self.job = job
    def ejob(self):
        print(f'current job: {self.job}')

class emp_detail(job,salary): #multiple inheritance
    def detail(self):
        self.display()
        self.curr_salary()
        self.ejob()


e1 = emp_detail(1,'smith',10000,'clerk')
e1.detail()


# 
a =[1,3,5].__len__()
print(a)