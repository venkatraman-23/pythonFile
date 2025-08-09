class shape:
    def __init__(self):
        self.area=0
    def printarea(self):
        print("the area is:  ")
        
        pass
class rectangle:
    def calculate(self,length,breadth):
        print("area of rectangle:  ",length*breadth)
    
class circle:
    def circle(self,radius):
        print("radius of circle:  ",3.14*radius*radius)
c1=circle()
c1.circle(4)
r1=rectangle()
r1.calculate(2,3)