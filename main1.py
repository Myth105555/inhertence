class bird:
    def __init__(self,name,color):
        self.name=name
        self.color=color
    def display(self):
        print("your name is ",self.name)
        print("your id_number is",self.color)
class child(bird):
    def __init__(self,name,color,feather_color,feet):
        self.feather_color=feather_color
        self.feet=feet
        self.name=name
        self.color=color
        super().__init__(name,color)
    def screen(self):
        print("your feather_color is",self.feather_color)
        print("your salary is ",self.feet)
ob=child("duck","white","yellow","padded")
ob.display()
ob.screen()