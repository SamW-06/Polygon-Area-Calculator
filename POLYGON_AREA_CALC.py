from abc import ABC, abstractmethod
class Rectangle(ABC):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_width(self,width):
        self.width = width

    def set_height(self,height):
        self.height = height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2*self.width + 2*self.height

    def get_diagonal(self):
        return (pow(self.width*self.width+self.height*self.height,0.5)) 

    def get_picture(self):
        if self.width>50 or self.height>50:
            return 'Too big for picture.'
        picture = ''
        for i in range(0,self.height):
            picture += '*'*self.width +'\n'
        return picture

    def __str__(self):
        return f'Rectangle(width={self.width}, height={self.height})'

    def get_amount_inside(self,shape):
        num_fit = 0
        num_fit = int((self.width/shape.width*self.height/shape.height))
        return num_fit

class Square(Rectangle):
    def __init__(self,length):
        super().__init__(length,length)
    
    def set_width(self,length):
        self.width = length
        self.height = length

    def set_height(self,length):
        self.width = length
        self.height = length

    def set_side(self,length):
        self.height = length
        self.width = length

    def __str__(self):
        return f'Square(side={self.width})'


rect = Rectangle(4,8)
print(rect.get_diagonal())
print(rect.get_picture())

rect2 = Rectangle(3,6)
print(rect.get_amount_inside(rect2))