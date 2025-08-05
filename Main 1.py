class person(object):
    def __init__(self,name,Id):
        self.name=name
        self.Id=Id
    def display(self):
        print(self.name)
        print(self.Id)
class employee(person):
    def __init__(self,name,Id,salary):
        self.salary=salary 
        person.__init__(self,name,Id)
ob=employee("Sukanya",1113,90000000000)
ob.display() 