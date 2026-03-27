class Rectangle():
    def __init__(self,l,w):
        self.length=l
        self.width=w

    def r_area(self):
        return self.length*self.width
        
newrect=Rectangle(10,5)
print("Dimension of rectangle-length: %d width %d"%(newrect.length,newrect.width))
print("Area of Rectangle:",newrect.r_area())