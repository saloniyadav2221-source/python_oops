#access modifiers
#outside of class
'''class student:
    def __init__(self):
        self.name="xyz"
a=student()
print(a.name)'''

#inside of class
'''class student:
    def __init__(self):
        self.name="xyz"
        print(self.name)
a=student()'''

#protected
#inside
'''class student:
    def __init__(self):
        self._name="xyz"
        print(self._name)
a=student()
print(a._name)'''

#outside
'''class student:
    def show (self):
        self._name="xyz"
        print(self._name)
a=student()
a.show()
print(a._name)'''

#private
'''class student:
    def __init__(self):
        self.__name="xyz"
        print(self.__name)
a=student()'''


#Oops Inheritance
#single
'''class parentclass:
    def show(self):
        self.name="js"
class childclass(parentclass):
    def copa(self):
        print(self.name)
a=childclass()
a.show()
a.copa()'''

#Multipal inheritance
'''class mother:
    def __init__(self):
        print("this is mother class")
class father:
    def __init__(self):
        print("this is father class")
class son(mother,father):
    def __init__(self):
        mother.__init__(self)
        father.__init__(self)
        print("this is son class")
s=son()'''

#multilavel inheritance

class iti:
    def js(self):
        print("this is js iti")
class trade(iti):
    def copa(self):
        print("this is copa class")
class python(trade):
    def python(self):
        print("this is python")
a=python()
a.copa()
a.js()
a.python()