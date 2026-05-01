'''class student:
    name="saloni"
a=student()
b=student()
c=student()
print(b.name)'''

#Encopsulation

'''class copa:
    def show(uyy):
        print("hello student")
c=copa()
c.show()'''


'''class copa:
    def student_data(self):
        self.name="saloni"
        self.trade="copa"
    def show(self):
        print(self.name)
        print(self.trade)
a=copa()
a.student_data()
a.show()'''


'''class copa:
    def student_data(self,name,trade):
        self.name=name
        self.trade=trade
    def show(self):
        print(self.name)
        print(self.trade)
a=copa()
a.student_data("llk",20)
a.show()'''


'''class copa:
    def __init__(self):
        self.name="shalu"
        self.trade="fitter"
    def show(self):
        print(self.name)
        print(self.trade)
a=copa()
a.show()'''


'''class bank:
    def __init__(self):
        self.balance=100
        print("balance",self.balance)
    def deposite(self,amount):
        self.balance+=amount 
        print("total bal",self.balance)
    def withdraw(self,w):
        self.balance-=w
        print("total amount",self.balance)
b=bank()
b.deposite(200)

b.withdraw(100)'''

