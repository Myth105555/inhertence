class person:
    def __init__(self,name,id_number):
        self.name=name
        self.id_number=id_number
    def display(self):
        print("your name is ",self.name)
        print("your id_number is",self.id_number)
class employee(person):
    def __init__(self,name,id_number,salary,post):
        self.salary=salary
        self.post=post
        person.__init__(self,name,id_number)
    def screen(self):
        print("your post is",self.post)
        print("your salary is ",self.salary)
ob=employee("lion",9,8000,"president")
ob.display()
ob.screen()
        

        